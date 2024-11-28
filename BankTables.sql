CREATE DATABASE Bank;
USE Bank;

CREATE TABLE Customers(
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(60) NOT NULL,
    last_name VARCHAR(60) NOT NULL,
    Email VARCHAR(60) NOT NULL UNIQUE,
    phone_number VARCHAR(13) NOT NULL,
    address VARCHAR(50) NOT NULL
);

CREATE TABLE Accounts(
    account_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    balance DECIMAL(15, 2) NOT NULL,
    account_status ENUM('Active', 'Inactive') NOT NULL,
    account_type ENUM('Checking', 'Savings', 'Credit Card') NOT NULL,
    CONSTRAINT fk_customer_id FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
                            ON DELETE CASCADE
);

CREATE TABLE Transactions(
    transaction_id INT PRIMARY KEY AUTO_INCREMENT,
    account_id INT NOT NULL,
    amount FLOAT NOT NULL,
    transaction_date DATE NOT NULL,
    transaction_type ENUM('Debit', 'Credit', 'Check') NOT NULL,
    CONSTRAINT fk_account_id FOREIGN KEY (account_id) REFERENCES Accounts(account_id)
                            ON DELETE CASCADE
);

CREATE TABLE Loan(
    loan_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    loan_amount DECIMAL(15,2) NOT NULL,
    interest_rate DECIMAL(5,2) NOT NULL,
    loan_status ENUM('Approved', 'Pending', 'Closed') NOT NULL,
    CONSTRAINT fk_customer1_id FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
                        ON DELETE CASCADE
);

CREATE TABLE TransactionCard(
    transaction_card_id INT PRIMARY KEY AUTO_INCREMENT,
    transaction_id INT NOT NULL,
    card_type ENUM('Credit Card', 'Debit Card', 'Check') NOT NULL,
    CONSTRAINT fk_transaction_id FOREIGN KEY (transaction_id) REFERENCES Transactions(transaction_id)
                        ON DELETE CASCADE
);