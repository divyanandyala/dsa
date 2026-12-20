def calculate_salary(basic):
    hra=basic*0.20
    da=basic*0.10

    gross=basic+hra+da
    print("Basic Salary:", basic)
    print("HRA:", hra)
    print("DA:", da)
    print("Gross Salary:", gross)


calculate_salary(200000)