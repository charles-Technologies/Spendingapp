# Personal Finance Tracker - Project Presentation

## Slide 1: Title Slide
**Personal Finance Tracker Web App**

- Built with Python, Streamlit, SQLite, Pandas, and Matplotlib
- Presented by: [Your Name]
- Date: April 24, 2026

## Slide 2: Project Overview
- **Purpose**: A simple web application to track personal expenses and manage budgets.
- **Target Users**: Individuals looking to monitor their spending habits.
- **Key Features**:
  - Add and view expenses
  - Set monthly budgets per category
  - Visualize spending with charts
  - Receive budget warnings

## Slide 3: Technologies Used
- **Frontend/UI**: Streamlit - For creating the web interface
- **Database**: SQLite - Lightweight database for storing expenses and budgets
- **Data Handling**: Pandas - For reading and manipulating data from SQLite
- **Visualization**: Matplotlib - For generating pie charts
- **Language**: Python - Core programming language

## Slide 4: Database Schema
- **Expenses Table**:
  - id (Primary Key)
  - amount (REAL)
  - category (TEXT: Food, Transport, Rent, Other)
  - description (TEXT)
  - date (TEXT)
- **Budgets Table**:
  - category (Primary Key)
  - budget (REAL)

## Slide 5: Core Features
### Adding Expenses
- Form with fields: Amount, Category, Description, Date
- Saves to SQLite database
- Shows success message

### Setting Budgets
- Form to set budget for each category
- Stores in budgets table
- Can be updated anytime

### Viewing Data
- Table displaying all expenses
- Total spending calculation
- Pie chart for category-wise spending

## Slide 6: Budget Management
- **Budget Status Section**:
  - Displays spending vs. budget for each category
  - Warnings for exceeding budget
  - Alerts when nearing 80% of budget
  - Shows "No budget set" if unlimited

## Slide 7: User Interface Screenshots
*(Include screenshots here if possible)*

- Main dashboard with forms and displays
- Example of adding an expense
- Budget status with warnings

## Slide 8: Code Structure
- **Single File**: Everything in `app.py`
- **Sections**:
  - Imports
  - Database setup
  - Functions (add_expense, set_budget)
  - UI components (forms, displays)
- Clean, beginner-friendly code

## Slide 9: How to Run the App
1. Install dependencies:
   ```
   pip install streamlit pandas matplotlib
   ```
2. Run the app:
   ```
   streamlit run app.py
   ```
3. Access at: http://localhost:8501

## Slide 10: Future Enhancements
- Add income tracking
- Export data to CSV
- User authentication
- Monthly reports
- More chart types (bar charts, trends over time)

## Slide 11: Challenges Faced
- Integrating SQLite with Streamlit forms
- Handling budget comparisons and warnings
- Ensuring data persistence across sessions

## Slide 12: Conclusion
- The Personal Finance Tracker is a functional, simple app for expense management.
- Demonstrates use of Python web frameworks and data visualization.
- Easy to extend and customize.

## Slide 13: Q&A
- Questions?</content>
<parameter name="filePath">/workspaces/Spendingapp/presentation.md