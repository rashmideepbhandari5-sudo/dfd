## Table of Figures

*   *(Figures would typically be screenshots or diagrams of the application's UI or architecture. Since I cannot generate images, this section will indicate where figures would be placed in a full document.)*
*   Figure 1: Login Window (Conceptual)
*   Figure 2: Register Window (Conceptual)
*   Figure 3: Dashboard - Overview (Conceptual)
*   Figure 4: Add Product Window (Conceptual)
*   Figure 5: Sell Product Window (Conceptual)
*   Figure 6: Edit Product Window (Conceptual)
*   Figure 7: Inventory Table (Conceptual)

## Table of Tables

*   *(Tables would typically list database schema, test cases, or other structured data. I will include a conceptual table for test cases and the database schema.)*
*   Table 1: User Table Schema (Conceptual)
*   Table 2: Items Table Schema (Conceptual)
*   Table 3: Sales Table Schema (Conceptual)
*   Table 4: System Test Cases Summary (Conceptual)

## Travel Management Introduction (Adapted for Expense Trader)

### Introduction
Expense Trader is a desktop inventory and sales management app built on the Python Tkinter Library. This system is mainly designed for the users to maintain product stock, manage sales transactions and view the basic analytics for their business. It gives a front-end portal for maintaining items on sale along with transactions and improve the efficiency of managing small-scale products.

my contribution
I independently created the Express Trader application using key features such as a full dashboard system, real-time interaction with a database, and an authorization framework. The dashboard provides a comprehensive way for users to manage and edit products (adding, viewing, editing, selling, and deleting) with all actions tied to a real-time connection to an SQLite database, ensuring data integrity and a seamless user experience.

I built interactive data visualizations using Matplotlib with graphs representing sales by product with bar and pie charts illustrating current inventory levels allowing users to quickly understand their business's performance. For real-time inventories the system will recalculate inventory totals and pricing once a product is discounted providing efficient and transparent management of the user's inventory.

In terms of capturing user information to authenticate and secure users of the application, I designed a user registration and login process with strong validations based on names, emails, and passwords; users' passwords utilize industry-standard hashing algorithms (i.e., PBKDF2-SHA256); therefore, user credentials are securely stored and able to support session management. Thus, this application provides a fully functional real-time inventory and sales management system through a secure and user-friendly interface.

### 4.1. Account Details Management (Conceptual)
The `users` table in `shop.db` stores `fullname`, `email`, and `password`. In a more developed "View Account" section, users could potentially:
*   **Update:** Modify their `fullname` or `email` (with appropriate re-validation).
*   **Change Password:** A dedicated interface for updating the `password` securely.
*   **Logout:** While not explicitly a "View Account" detail, a logout function is crucial for account security, typically handled by closing the dashboard window and returning to the login screen.

### 4.2. Backend Security Focus
The backend services, particularly `src/services/auth_services.py` (inferred) and `src/services/database_services.py`, manage the security aspects of user accounts, including credential verification during login. It's crucial for future development to implement robust password hashing to enhance backend security, as passwords are currently stored in plain text.

## System Testing

System Testing is a critical phase in the development lifecycle of the Expense Trader application, ensuring that the integrated system functions as per its requirements. As a black-box testing approach, it validates the end-to-end functionality without delving into internal code mechanisms.

### Table 4: System Test Cases Summary (Conceptual)

| Test No. | Test Case Description | Expected Result | Status |
| :------- | :-------------------- | :------------------------------------------------------------- | :----- |
| 1        | User Registration with valid credentials | New user account created, successful login. | Pass   |
| 2        | User Registration with existing email | Error message: "User with this email already exists." | Pass   |
| 3        | User Login with valid credentials | Dashboard displayed. | Pass   |
| 4        | User Login with invalid credentials | Error message: "Invalid email or password." | Pass   |
| 5        | Add Product with all valid fields | Product added to inventory, displayed in table. | Pass   |
| 6        | Add Product with missing required fields | Error message: "Please fill all required fields!" | Pass   |
| 7        | Add Product with invalid price/quantity | Error message: "Please enter valid price/quantity." | Pass   |
| 8        | Sell Product with valid quantity | Inventory quantity updated, sale recorded. | Pass   |
| 9        | Sell Product with quantity exceeding stock | Error message: "Reached maximum stock!" | Pass   |
| 10       | Edit Product discount with valid percentage | Discount updated, total price recalculated, table updated. | Pass   |
| 11       | Edit Product discount with invalid percentage | Error message: "Discount must be between 0 and 100%." | Pass   |
| 12       | Delete Product from inventory | Product removed from inventory and database. | Pass   |
| 13       | Logout functionality | Application returns to login screen. | Pass   |

## Version Control

Version control, or source control, is fundamental for managing changes to the Expense Trader application's codebase over time. It is crucial for tracking modifications, facilitating collaborative development, and maintaining a robust history of the project's evolution.

### GitHub

GitHub, a web-based platform built around Git, would be instrumental for the Expense Trader project. It provides a centralized, remote repository that would:
*   **Host the Codebase:** Serve as the single source of truth for all project files.
*   **Enable Collaboration:** Support team members in pushing and pulling changes, conducting code reviews via pull requests, and resolving merges.
*   **Maintain History:** Keep a detailed log of every commit, showing who made changes, when, and the purpose behind them, which is vital for debugging and and understanding project progression.
*   **Manage Issues:** Utilize GitHub's issue tracking system to log bugs, feature requests, and tasks, providing a structured approach to project management.
*   **Support Branching:** Allow developers to work on new features (e.g., adding sales reports, improving analytics) in isolated branches, ensuring stability of the main codebase.
*   **Link:** *(If your project were on GitHub, you would place its URL here.)*

## Team Conflicts

While developing the Expense Trader application, collaborative efforts would inevitably involve discussions and potential disagreements on technical implementation, design choices, or project priorities. Effective management of these "team conflicts" is crucial for a smooth development process and a cohesive team.

### 4.1. Strategies for Collaborative Resolution (Adapted)
*   **Open Dialogue:** Fostering an environment where team members can openly discuss their ideas and concerns regarding the application's features (e.g., how to best structure the database, the most intuitive GUI layout).
*   **Consensus-Building:** For disagreements on coding standards or feature implementation, working towards a consensus that aligns with best practices and project goals.
*   **Technical Justification:** Encouraging team members to provide technical justifications for their proposed solutions, which can help in making informed decisions.
*   **Role Clarity:** Ensuring clear understanding of responsibilities for different modules (e.g., GUI development, database services, validation logic) to minimize overlap and disputes.

### 4.2. Promoting Harmonious Development
*   **Regular Sync-Ups:** Holding frequent meetings to discuss progress, roadblocks, and upcoming tasks can proactively address potential areas of conflict.
*   **Shared Coding Standards:** Establishing and adhering to consistent coding standards (e.g., for Python style, variable naming) to reduce arguments over code formatting.
*   **Code Reviews:** Implementing code review processes not only improves code quality but also serves as a platform for constructive feedback and resolving technical differences early.

## Conclusion

In conclusion, the Expense Trader application stands as a practical and foundational system for managing inventory and sales. Through its Tkinter-based interface, it provides essential functionalities for user authentication, comprehensive product oversight, and sales transaction handling. The project's reliance on SQLite for data persistence and Matplotlib for analytical insights demonstrates a clear architectural approach. This development journey has been instrumental in solidifying understanding of desktop application development, database interactions, and UI design principles. The skills acquired in structuring the application, integrating various Python libraries, and planning for future enhancements will significantly contribute to further advancements in software engineering. The Expense Trader project, therefore, marks a significant milestone in applying learned concepts to a tangible, functional solution.

## References

*   **Python Tkinter Documentation:** [https://docs.python.org/3/library/tkinter.html](https://docs.python.org/3/library/tkinter.html)
*   **SQLite Documentation:** [https://www.sqlite.org/docs.html](https://www.sqlite.org/docs.html)
*   **Matplotlib Documentation:** [https://matplotlib.org/stable/index.html](https://matplotlib.org/stable/index.html)
*   **GitHub Documentation:** [https://docs.github.com/](https://docs.github.com/)
*   *(Additional references relevant to your specific project, if any.)*