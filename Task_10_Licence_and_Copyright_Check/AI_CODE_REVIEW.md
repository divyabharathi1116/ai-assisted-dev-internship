# AI Code Review – Licensing, Duplicate Detection, and Safe Reuse

> **Important Note:** This document provides general engineering guidance based on official product and licensing documentation—not legal advice.

---

## 1. How AI Coding Tools Can Generate Code Resembling Public Code
AI coding assistants are trained on large collections of source code and technical text. When a prompt asks for a standard algorithm, helper function, or boilerplate pattern, the model can sometimes generate code that is identical or nearly identical to snippets found in public repositories. For that reason, developers should never assume that all AI-generated code is automatically free of copyright or licence restrictions.

---

## 2. GitHub Copilot's Duplicate-Code Detection Feature
According to official GitHub Copilot documentation (`docs.github.com/en/copilot`), Copilot provides a built-in public-code filter controlled by the **Suggestions matching public code** setting:

- **How it works:** When Copilot generates a suggestion, it compares the generated code (along with roughly **150 characters** of surrounding context) against an index of public code hosted on GitHub.com.
- **Two configuration modes:**
  1. **Block:** Suppresses any suggestion that matches or nearly matches public GitHub code so it is not shown in the editor.
  2. **Allow (with Code Referencing):** Shows the suggestion along with **code referencing** details—listing matching public repositories and their associated licences in the IDE or logs so you can review them before deciding whether to use the code.

*(Enterprise or organization administrators may lock this setting across all seats in an organization.)*

---

## 3. Why Developers Should Check Matching-Code Suggestions and Licences
Even if a snippet compiles cleanly, ignoring its source licence can introduce serious issues:
- **Licence incompatibility:** Copying a GPLv3-matched module into a proprietary or MIT-licensed app without following GPLv3's source-disclosure and same-licence rules violates the GPLv3 licence.
- **Missing attribution:** Using MIT, BSD, or Apache 2.0 code without keeping the original copyright notice (or Apache `NOTICE` file) fails the conditions of those licences.
- **Unlicensed public code:** A snippet from a public repo with no `LICENSE` file remains under default copyright ("all rights reserved").

---

## 4. How to Review Third-Party Code Before Reuse
Follow this checklist before copying any third-party or AI-suggested snippet:
1. **Check if a public-code match exists** (e.g., enable Copilot's public-code filter or inspect code referencing results).
2. **Locate the source licence** (`LICENSE`, `NOTICE`, or file headers) and confirm it is compatible with your project's licence.
3. **Preserve required notices** (copyright, licence text, and change notices if required).
4. **Understand and test the code** yourself—verify logic, edge cases, and security rather than copying blindly.
5. **Prefer standard libraries or small original implementations** when a third-party snippet has unclear licensing.

---

## 5. How to Avoid Copyright Violations
- Enable duplicate-code filtering / code referencing in your AI coding tool.
- Never paste proprietary company code or unlicensed snippets from random blogs/repositories without checking terms.
- Document third-party attributions clearly in `NOTICE` or `THIRD_PARTY_LICENSES` when reusing open-source components.
- For small beginner tasks or utility functions, read the concept and write clean, original code yourself.

---

## 6. Practical Examples of Safe and Unsafe Code Reuse

### Safe Reuse Example
- **Scenario:** You install a popular Python library licensed under the **MIT License** via `pip` (or review an MIT-licensed helper flagged by code referencing), read its `LICENSE` file, keep the MIT copyright and permission notice in your project's third-party notices, and test it thoroughly.
- **Why it is safe:** The licence is explicit, permissive, compatible with your project, and its attribution condition is fulfilled.

### Unsafe Reuse Example
- **Scenario:** You ask an AI tool for a full module, accept a 60-line snippet verbatim that matches a **GPLv3** or **unlicensed** public repository (ignoring code referencing or disabling public-code checks), delete any header comments, and publish it under your own name in a closed-source or MIT-only project.
- **Why it is unsafe:** Reusing unlicensed code violates default copyright, and stripping attribution or ignoring GPLv3 copyleft obligations violates the open-source licence.
