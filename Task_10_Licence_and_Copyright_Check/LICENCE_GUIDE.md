# Software Licence and Copyright Guide

> **Important Note:** This guide is for **general educational purposes only** and does **not** constitute legal advice. When making commercial or organizational licensing decisions, always read the full official licence text and consult a legal or compliance team.

---

## 1. What Software Licensing Means
A **software licence** is a legal permission document attached to a software project that tells other people what they are allowed—and not allowed—to do with the code (such as using, copying, modifying, sharing, or selling it), and under what conditions.

## 2. What Copyright Means
**Copyright** is the automatic legal protection granted to the creator of original work (including source code) as soon as it is written. Without a licence granting permission, default copyright law applies—meaning others generally **cannot** legally copy, modify, or redistribute the code, even if it is publicly visible on the internet.

## 3. MIT License
The **MIT License** is a short, permissive open-source licence.
- **Permissions:** Commercial use, modification, distribution, and private use.
- **Conditions:** You must include the original **copyright notice and MIT permission notice** in all copies or substantial portions of the software.
- **Key trait:** Does not require you to release your own project's source code or use the MIT License for modifications.

## 4. Apache 2.0 License
The **Apache License 2.0** is a permissive open-source licence widely used in enterprise and cloud projects.
- **Permissions:** Commercial use, modification, distribution, private use, plus an explicit **patent grant** from contributors.
- **Conditions:**
  - Preserve copyright, patent, trademark, and attribution notices.
  - Include prominent notices stating any modifications made to files.
  - If the original repository includes a `NOTICE` file, include a readable copy of its attribution notices in your distribution.

## 5. GNU GPL License (e.g., GPLv3)
The **GNU General Public License (GPL)** is a strong **copyleft** open-source licence.
- **Permissions:** Commercial use, modification, distribution, private use, and (in GPLv3) an explicit patent grant.
- **Conditions:**
  - Preserve copyright and licence notices and clearly state changes made to the code.
  - **Same licence (Copyleft):** If you distribute software that modifies or incorporates GPL code, the combined distributed work must also be licensed under the **same GPL licence**.
  - **Disclose source:** You must make the complete corresponding source code available to recipients under the GPL.

## 6. BSD License (BSD 2-Clause and BSD 3-Clause)
The **BSD** licences are permissive open-source licences similar to the MIT License.
- **Conditions (BSD 2-Clause & 3-Clause):** Retain the copyright notice, list of conditions, and disclaimer in source code distributions, and reproduce them in documentation or materials for binary distributions.
- **Extra condition in BSD 3-Clause (Non-endorsement):** You may not use the names of the copyright holder or contributors to endorse or promote derived products without specific prior written permission.

## 7. Difference Between Open-Source and Proprietary Software
| Aspect | Open-Source Software | Proprietary Software |
|---|---|---|
| **Source Code Access** | Source code is shared publicly for inspection | Source code is kept private/closed by the owner |
| **Modification & Sharing** | Permitted according to the open-source licence | Restricted; usually forbidden without a commercial agreement |
| **Examples of Terms** | MIT, Apache 2.0, GPLv3, BSD | Commercial End-User Licence Agreements (EULAs) |

## 8. What Attribution Means
**Attribution** means giving proper credit to the original author or project by preserving their copyright notice, licence text, and (where required) `NOTICE` file or list of modifications.

## 9. When Attribution Is Required
Attribution is required whenever you copy, bundle, or distribute substantial portions of third-party code under almost every open-source licence (including MIT, BSD, Apache 2.0, and GPL). Even if you modify the code, the original copyright and licence notice must remain intact.

## 10. Why AI-Generated Code Must Be Checked Before Using It
AI coding models learn from massive datasets that include publicly available code. Because of this:
- AI tools **cannot guarantee** that every generated snippet is free of copyright or licence restrictions.
- An AI suggestion may closely match an existing GPL-licensed, Apache-licensed, or unlicensed repository.
- Reviewing AI suggestions protects your project from accidental licence conflicts and unverified third-party code.

## 11. When Generated Code Should Not Be Used
Do **not** blindly paste AI-generated code into your project when:
- A public-code matching filter flags that the snippet matches a repository with **no licence** (all rights reserved) or an **incompatible licence** (e.g., GPL code inside a closed-source or MIT-only project where you cannot comply with GPL terms).
- The generated snippet contains someone else's copyright header, personal data, or hardcoded credentials.
- You do not understand what the code does or cannot verify its correctness and security.

## 12. How to Identify Licence Restrictions
1. Check for a `LICENSE`, `LICENSE.md`, or `COPYING` file in the repository root.
2. Look for `NOTICE` files (common in Apache 2.0 projects) and file-level SPDX headers (`SPDX-License-Identifier: ...`).
3. Verify the exact licence conditions on [choosealicense.com](https://choosealicense.com/) or [opensource.org/licenses](https://opensource.org/licenses).
4. If a repository has **no licence file**, treat it as **all rights reserved** and do not copy its code without explicit written permission from the author.
