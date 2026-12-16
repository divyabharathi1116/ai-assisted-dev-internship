import os
import uuid
from datetime import datetime, timezone
from database import get_connection

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg"}
MAX_IMAGE_BYTES = 2 * 1024 * 1024  # 2 MB limit
VALID_DEFECT_ZONES = ("Outlet Flange", "Volute Neck", "Impeller Hub", "Mounting Foot", "Other")
VALID_STATUSES = ("OPEN", "INSPECTED", "CORRECTIVE_ACTION", "CLOSED")


def validate_and_save_claim_image(filename, file_bytes, upload_dir):
    """
    Strictly validate uploaded defect photo by extension, magic header bytes, and size (<= 2 MB).
    Saves using a fresh UUID filename so untrusted user paths never touch disk.
    """
    if not filename:
        return ""

    ext = os.path.splitext(filename.strip())[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported image format. Only PNG and JPG/JPEG files are allowed.")

    if not file_bytes or len(file_bytes) > MAX_IMAGE_BYTES:
        raise ValueError("Image file must be non-empty and at most 2 MB.")

    is_png = file_bytes.startswith(b"\x89PNG\r\n\x1a\n")
    is_jpeg = file_bytes.startswith(b"\xff\xd8\xff")
    if ext == ".png" and not is_png:
        raise ValueError("File content does not match PNG header signature.")
    if ext in (".jpg", ".jpeg") and not is_jpeg:
        raise ValueError("File content does not match JPEG header signature.")

    os.makedirs(upload_dir, exist_ok=True)
    safe_name = f"{uuid.uuid4().hex}{ext}"
    with open(os.path.join(upload_dir, safe_name), "wb") as handle:
        handle.write(file_bytes)
    return safe_name


def create_casting_batch(data, db_path=None):
    """Register a foundry heat/batch with pattern code and pouring date."""
    heat_number = str(data.get("heat_number", "")).strip().upper()
    pump_model = str(data.get("pump_model", "")).strip()
    pattern_code = str(data.get("pattern_code", "")).strip().upper()
    pouring_date = str(data.get("pouring_date", "")).strip()
    supplier_grade = str(data.get("supplier_grade", "FG200 Grey Iron")).strip()

    if not heat_number or not pump_model or not pattern_code or not pouring_date:
        raise ValueError("Heat number, pump model, pattern code, and pouring date are required.")
    try:
        datetime.strptime(pouring_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Pouring date must follow YYYY-MM-DD.")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        existing = conn.execute("SELECT id FROM casting_batches WHERE heat_number = ?", (heat_number,)).fetchone()
        if existing is not None:
            raise ValueError(f"Heat number '{heat_number}' already exists.")
        cur = conn.execute(
            """
            INSERT INTO casting_batches (heat_number, pump_model, pattern_code, pouring_date, supplier_grade, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (heat_number, pump_model, pattern_code, pouring_date, supplier_grade, now),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def create_warranty_claim(data, image_filename="", image_bytes=b"", upload_dir=None, db_path=None):
    """Record a field warranty claim linked to a casting batch with optional validated defect photo."""
    claim_code = str(data.get("claim_code", "")).strip().upper()
    defect_zone = str(data.get("defect_zone", "")).strip()
    if not claim_code:
        raise ValueError("Claim code is required.")
    if defect_zone not in VALID_DEFECT_ZONES:
        raise ValueError(f"Defect zone must be one of: {', '.join(VALID_DEFECT_ZONES)}.")

    try:
        batch_id = int(data.get("batch_id", ""))
    except (TypeError, ValueError):
        raise ValueError("Please select a valid casting batch.")

    try:
        months_in_field = float(data.get("months_in_field", ""))
        if months_in_field < 0:
            raise ValueError("Months in field cannot be negative.")
    except (TypeError, ValueError):
        raise ValueError("Months in field must be a valid non-negative number.")

    try:
        claim_cost = float(data.get("claim_cost_inr", ""))
        if claim_cost < 0:
            raise ValueError("Claim cost cannot be negative.")
    except (TypeError, ValueError):
        raise ValueError("Claim cost must be a valid non-negative number.")

    saved_image = ""
    if image_filename:
        target_dir = upload_dir or os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
        saved_image = validate_and_save_claim_image(image_filename, image_bytes, target_dir)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        batch = conn.execute("SELECT id FROM casting_batches WHERE id = ?", (batch_id,)).fetchone()
        if batch is None:
            raise ValueError("Selected casting batch does not exist.")
        dup = conn.execute("SELECT id FROM warranty_claims WHERE claim_code = ?", (claim_code,)).fetchone()
        if dup is not None:
            raise ValueError(f"Claim code '{claim_code}' already exists.")

        cur = conn.execute(
            """
            INSERT INTO warranty_claims (
                claim_code, batch_id, defect_zone, months_in_field, claim_cost_inr,
                inspection_status, suspected_factor, image_filename, notes, reported_at
            )
            VALUES (?, ?, ?, ?, ?, 'OPEN', ?, ?, ?, ?)
            """,
            (
                claim_code,
                batch_id,
                defect_zone,
                round(months_in_field, 1),
                round(claim_cost, 2),
                str(data.get("suspected_factor", "Pending Metallurgical Review")).strip() or "Pending Metallurgical Review",
                saved_image,
                str(data.get("notes", "")).strip(),
                now,
            ),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def update_claim_inspection(claim_id, status, suspected_factor, db_path=None):
    """Update inspection workflow status for QA engineering tracking."""
    clean_status = str(status).strip().upper()
    if clean_status not in VALID_STATUSES:
        raise ValueError("Invalid inspection status.")
    conn = get_connection(db_path)
    try:
        conn.execute(
            "UPDATE warranty_claims SET inspection_status = ?, suspected_factor = ? WHERE id = ?",
            (clean_status, str(suspected_factor or "").strip(), claim_id),
        )
        conn.commit()
    finally:
        conn.close()


def list_batches(db_path=None):
    conn = get_connection(db_path)
    try:
        return [dict(r) for r in conn.execute("SELECT * FROM casting_batches ORDER BY id DESC").fetchall()]
    finally:
        conn.close()


def list_claims(defect_zone=None, status=None, db_path=None):
    """List warranty claims joined with batch/pattern metadata, optionally filtered."""
    conn = get_connection(db_path)
    try:
        query = """
            SELECT c.*, b.heat_number, b.pump_model, b.pattern_code, b.pouring_date
            FROM warranty_claims c
            JOIN casting_batches b ON b.id = c.batch_id
            WHERE 1=1
        """
        params = []
        if defect_zone and defect_zone != "ALL":
            query += " AND c.defect_zone = ?"
            params.append(defect_zone)
        if status and status != "ALL":
            query += " AND c.inspection_status = ?"
            params.append(status)
        query += " ORDER BY c.id DESC"
        return [dict(r) for r in conn.execute(query, params).fetchall()]
    finally:
        conn.close()
