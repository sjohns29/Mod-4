
class Employee:
    def __init__(self, firstName, lastName, employeeID, dependents, wage, hours):
        self.firstName = firstName
        self.lastName = lastName
        self.employeeID = employeeID
        self.dependents = dependents
        self.wage = wage
        self.hours = hours
        self.grossPay = wage * hours

    def __str__(self):
        return (f"\nFirst Name: {self.firstName}"
                f"\nLast Name: {self.lastName}"
                f"\nEmployee ID: {self.employeeID}"
                f"\nDependents: {self.dependents}"
                f"\nPayrate: ${self.wage:.2f}/hour"
                f"\nHours: {self.hours}"
                f"\nGross Pay: ${self.grossPay:.2f}"
                )


class PayStub(Employee):
    def __init__(self, firstName, lastName, employeeID, wage, hours, dependents, ytd_pay):
        super().__init__(firstName, lastName, employeeID, dependents, wage, hours)
        self.ytd_pay = ytd_pay
        self.federal = 0
        self.netPay = self.grossPay

    def tax_logic(self):

        # Federal tax brackets
        if self.ytd_pay <= 11925:
            rate = 0.10
        elif self.ytd_pay <= 48475:
            rate = 0.12
        elif self.ytd_pay <= 103358:
            rate = 0.22
        elif self.ytd_pay <= 197300:
            rate = 0.24
        elif self.ytd_pay <= 626350:
            rate = 0.32
        elif self.ytd_pay <= 751600:
            rate = 0.35
        else:
            rate = 0.37

        self.federal = self.grossPay * rate
        self.medicare = 0.0145 * self.grossPay
        self.social_security = 0.062 * self.grossPay
        self.local_tax = 0.0157 * self.grossPay
        self.state = 0.03 * self.grossPay

        # Net pay calculation
        self.netPay = self.grossPay - sum(
            [self.federal, self.medicare,
             self.social_security, self.local_tax,self.state])

        return self.netPay

    def __str__(self):
        return (super().__str__() +
                f"\nFederal Tax: ${self.federal:.2f}"
                f"\nMedicare: ${self.medicare:.2f}"
                f"\nSocial Security: ${self.social_security:.2f}"
                f"\nLocal Tax: ${self.local_tax:.2f}"
                f"\nState Tax: ${self.state:.2f}"
                f"\nNet Pay: ${self.netPay:.2f}"
                )


p = PayStub("Seth", "L", "1", wage=33.25, hours=20, dependents=0, ytd_pay=58000)
p.tax_logic()
print(p)
