# Advanced Banking System

## Description

A secure, feature-rich banking system simulation built in Python that allows multiple users to create accounts, perform financial transactions, and maintain persistent data storage. This system demonstrates core banking functionalities with a focus on security, data persistence, and user-friendly interface design.

## Key Features

### Security
- **PIN-based Authentication**: 4-digit PIN protection for each account
- **Login Attempt Limiting**: Maximum 3 attempts before temporary lockout
- **PIN Change Functionality**: Users can update their PIN after verification
- **Session Management**: Users stay logged in until explicitly logging out

### Account Management
- **Multi-User Support**: Create and manage multiple independent accounts
- **Account Creation**: New users can sign up with unique usernames
- **Data Persistence**: All account data saved to JSON file automatically
- **Balance Tracking**: Real-time balance updates after each transaction

### Financial Operations
- **Deposit Funds**: Add money to any account with validation
- **Withdraw Funds**: Remove money with sufficient funds checking
- **Transfer Money**: Send funds between different user accounts
- **Balance Inquiry**: Check current account balance at any time

### Transaction Features
- **Complete History**: View all past transactions with timestamps
- **Transaction Details**: Includes type, amount, and resulting balance
- **Transfer Records**: Both parties can see transfer transactions
- **Chronological Display**: Newest transactions shown first

## Technical Implementation

### Data Storage
- **JSON Format**: Human-readable, easy to backup and restore
- **Automatic Saving**: Changes saved immediately after each transaction
- **File-based Storage**: No database required, runs on any system

### Code Quality
- **Modular Design**: Each banking operation in its own function
- **Comprehensive Comments**: Detailed documentation throughout
- **Error Handling**: Robust input validation and exception catching
- **Type Hints**: Function signatures show expected data types


- Python 3.6 or higher
- No external libraries required (uses only standard library)
