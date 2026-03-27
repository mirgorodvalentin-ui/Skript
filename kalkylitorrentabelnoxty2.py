#=======Ввод данных =====
print('Операционная деятельность:')
revenue=float(input('Выручка: '))
expense=float(input('Расходы: '))

print('\nФинансовая деятельность: ')
fin_income=float(input('Поступления (кредиты и тд):'))
fin_expense=float(input('Списания (возврат кредитов и тд):'))

print('\nИнвестиционная деятельность:')
inv_income=float(input('Поступления инвестиций:'))
inv_expense=float(input('Списание инфестиций:'))

#===ПРибыль операционной деятельности ====
oper_profit=revenue-expense

#=== кэш флоу ===
cashflow=(revenue-expense)+(fin_income-fin_expense)+(inv_income-inv_expense)

#=== Рентабельность ===
if revenue !=0:
    rentabel=oper_profit/revenue*100
else:
    rentabel=0

#=== коэфицент автономии тупо отношение прибыли к займам ===
valutabalans=(revenue-expense)+(fin_income-fin_expense)
if valutabalans !=0:
    avtonimiy=(revenue-expense)/valutabalans
else: avtonimiy=0

#=== отношение прибыли и заемных средств==
if oper_profit !=0:
     debt_oper_profit= (fin_income-fin_expense)/oper_profit
else: debt_oper_profit=0

#=== финансовая устойчивость
net_assets=oper_profit+(fin_income-fin_expense)+(inv_income-inv_expense)
if valutabalans !=0:
    finans_stabilnost= net_assets/valutabalans
else: finans_stabilnost=0
# результат
print('\n Результат')
print(f' Операционная прибыль: {oper_profit}')
print(f'Чистый денежный поток: {cashflow} ')
print(f'Рентабeльность: {rentabel:2f}%')
print(f'кофициент автономии:{avtonimiy:2f}')
print(f'заем к прибыли: {debt_oper_profit:2f}')
print(f'Финансовая устойчивость:{finans_stabilnost:2f}')
