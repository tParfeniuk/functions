def credit_score(income,debt):
    if income<=0:
        return 'Відмовлено: некоректний дохід'
    elif debt*100/income>40:
        return "Відмовлено: високе кредитне навантаження"
    else:
        return "Схвалено"

m,n=map(int,input().split())
credit=credit_score(m,n)
print(credit)