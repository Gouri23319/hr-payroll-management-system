class Employee:
    def __init__(self, e_id, name, salary, email):
        self.e_id = e_id
        self.name = name
        self.salary = salary  # this is monthly Basic pay
        self.email = email
        self.hra = 0
        self.gross = 0
        self.pf = 0
        self.professional_tax = 0
        self.tax = 0   # monthly TDS (income tax)
        self.net = 0

    def calculate_salary(self):
        # ---- Step 1: Monthly Gross Components ----
        self.hra = 0.2 * self.salary
        self.gross = self.salary + self.hra

        # ---- Step 2: Annualize Gross for Tax Purposes ----
        annual_gross = self.gross * 12

        # ---- Step 3: Apply Standard Deduction (New Regime FY 2025-26) ----
        standard_deduction = 75000
        taxable_income = max(0, annual_gross - standard_deduction)

        # ---- Step 4: Slab-wise (Marginal) Tax Calculation ----
        annual_tax = self.calculate_slab_tax(taxable_income)

        # ---- Step 5: Rebate under Section 87A ----
        # Salaried individuals with taxable income up to 12L pay zero tax
        if taxable_income <= 1200000:
            annual_tax = 0

        # ---- Step 6: Health & Education Cess (4%) ----
        annual_tax_with_cess = annual_tax * 1.04

        self.tax = annual_tax_with_cess / 12  # convert to monthly TDS

        # ---- Step 7: Provident Fund (Employee contribution) ----
        self.pf = 0.12 * self.salary  # 12% of Basic, monthly

        # ---- Step 8: Professional Tax (state-level, simplified flat rate) ----
        self.professional_tax = 200 if self.gross > 15000 else 0

        # ---- Step 9: Net Pay ----
        self.net = self.gross - self.tax - self.pf - self.professional_tax

    @staticmethod
    def calculate_slab_tax(taxable_income):
        """
        New Tax Regime slabs, FY 2025-26:
        0-4L: 0%, 4-8L: 5%, 8-12L: 10%, 12-16L: 15%,
        16-20L: 20%, 20-24L: 25%, above 24L: 30%
        Tax is computed marginally — each slab's rate applies
        only to the income within that slab, not the whole amount.
        """
        slabs = [
            (400000, 0.00),
            (400000, 0.05),
            (400000, 0.10),
            (400000, 0.15),
            (400000, 0.20),
            (400000, 0.25),
            (float('inf'), 0.30)
        ]

        tax = 0
        remaining = taxable_income
        for slab_amount, rate in slabs:
            if remaining <= 0:
                break
            taxed_in_this_slab = min(remaining, slab_amount)
            tax += taxed_in_this_slab * rate
            remaining -= taxed_in_this_slab

        return tax

    def display_payslip(self):
        self.calculate_salary()

        print("\n--- Payslip ---")
        print("ID: ", self.e_id)
        print("Name: ", self.name)
        print("Basic: ", round(self.salary, 2))
        print("HRA: ", round(self.hra, 2))
        print("Gross: ", round(self.gross, 2))
        print("PF Deduction: ", round(self.pf, 2))
        print("Professional Tax: ", round(self.professional_tax, 2))
        print("TDS (Income Tax): ", round(self.tax, 2))
        print("Net Pay:", round(self.net, 2))