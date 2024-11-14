CREATE DATABASE Bank;

CREATE TABLE Customer(
    CustomerID INT PRIMARY KEY AUTO_INCREMENT,
    FirstName VARCHAR(60) NOT NULL,
    LastName VARCHAR(60) NOT NULL,
    Email VARCHAR(60) NOT NULL UNIQUE,
    PhoneNumber VARCHAR(13) NOT NULL,
    Address VARCHAR(50) NOT NULL
);

CREATE TABLE Accounts(
    AccountID INT PRIMARY KEY Auto_increment,
    CustomerID INT NOT NULL,
    Balance FLOAT NOT NULL,
    AccountStatus BOOl NOT NULL,
    AccountType VARCHAR(40) NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customer(CustomerID)
);

CREATE TABLE Transactions(
    TransactionID INT PRIMARY KEY,
    Account_ID INT NOT NULL,
    Amount FLOAT NOT NULL,
    TransactionDate DATE NOT NULL,
    CardType_ID INT,
    FOREIGN KEY (AccountID) REFERENCES Accounts(AccountID),
    FOREIGN KEY (CardType_ID) REFERENCES CardType(CardType_ID)
);

CREATE TABLE TransactionCard(
    CardType_ID INT PRIMARY KEY,
    TransactionID INT,
    Card_Type VARCHAR(20) NOT NULL
);

CREATE TABLE Loan(
    LoanID INT PRIMARY KEY,
    LoanAmount DECIMAL(15,2) NOT NULL,
    InterestRate DECIMAL(4,2) NOT NULL,
    CustomerID INT NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customer(CustomerID),
    LoanStatus VARCHAR(20) NOT NULL
);
