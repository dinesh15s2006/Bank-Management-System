#include <stdio.h>
#include <string.h>

struct bank {
    int acc_no;
    char name[50];
    float balance;
};

struct bank b[50];
int count = 0;

void create_account() {
    printf("\nEnter Account Number: ");
    scanf("%d", &b[count].acc_no);
    printf("Enter Account Holder Name: ");
    scanf("%s", b[count].name);
    printf("Enter Initial Balance: ");
    scanf("%f", &b[count].balance);
    count++;
    printf("Account Created Successfully!\n");
}

void view_account() {
    int acc, i, found = 0;
    printf("\nEnter Account Number: ");
    scanf("%d", &acc);
    for (i = 0; i < count; i++) {
        if (b[i].acc_no == acc) {
            printf("\nAccount Number: %d", b[i].acc_no);
            printf("\nName: %s", b[i].name);
            printf("\nBalance: %.2f\n", b[i].balance);
            found = 1;
            break;
        }
    }
    if (!found)
        printf("Account Not Found!\n");
}

void deposit() {
    int acc, i;
    float amt;
    printf("\nEnter Account Number: ");
    scanf("%d", &acc);
    printf("Enter Amount to Deposit: ");
    scanf("%f", &amt);
    for (i = 0; i < count; i++) {
        if (b[i].acc_no == acc) {
            b[i].balance += amt;
            printf("Amount Deposited Successfully!\n");
            return;
        }
    }
    printf("Account Not Found!\n");
}

void withdraw() {
    int acc, i;
    float amt;
    printf("\nEnter Account Number: ");
    scanf("%d", &acc);
    printf("Enter Amount to Withdraw: ");
    scanf("%f", &amt);
    for (i = 0; i < count; i++) {
        if (b[i].acc_no == acc) {
            if (b[i].balance >= amt) {
                b[i].balance -= amt;
                printf("Withdrawal Successful!\n");
            } else {
                printf("Insufficient Balance!\n");
            }
            return;
        }
    }
    printf("Account Not Found!\n");
}

void view_all_accounts() {
    int i;
    printf("\n--- All Account Details ---\n");
    for (i = 0; i < count; i++) {
        printf("\nAcc No: %d | Name: %s | Balance: %.2f",
               b[i].acc_no, b[i].name, b[i].balance);
    }
    printf("\n");
}

int main() {
    int choice;
    while (1) {
        printf("\n===== Bank Management System =====");
        printf("\n1. Create Account");
        printf("\n2. View Account");
        printf("\n3. Deposit");
        printf("\n4. Withdraw");
        printf("\n5. View All Accounts");
        printf("\n6. Exit");
        printf("\nEnter Your Choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1: create_account(); break;
            case 2: view_account(); break;
            case 3: deposit(); break;
            case 4: withdraw(); break;
            case 5: view_all_accounts(); break;
            case 6: return 0;
            default: printf("Invalid Choice!\n");
        }
    }
}
