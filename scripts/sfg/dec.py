import sys,subprocess
def dec(t):
    o=[]
    for c in t:
        if c in '\n ': o.append(c)
        elif ord(c)<128: o.append(chr(ord(c)+29))
        else: o.append({'Ĕ':'ń','Ğ':'ś','ē':'Ń','ĝ':'Ś','á':'ł','ü':'ć','ą':'ę','Ī':'ż','Ą':'Ą'}.get(c,c))
    return ''.join(o)
for y,f in [(2021,'Bilans_i_rachunek_zysków_i_strat_PGL_LP_2021.pdf'),(2022,'Bilans_i_rachunek_zysków_i_strat_PGL_LP_za_2022.pdf'),(2023,'Bilans_i_rachunek_zysków_i_strat_PGL_LP_za_rok_2023.pdf'),(2024,'Bilans_i_rachunek_zysków_i_strat_PGL_LP_za_rok_2024.pdf'),(2025,'Bilans_oraz_rachunek_zysków_i_strat_PGL_LP_za_2025.pdf')]:
    t=subprocess.run(['pdftotext','-layout','/mnt/user-data/uploads/Desktop/SFG/'+f,'-'],capture_output=True).stdout.decode('utf-8','replace')
    open(f'rzis_{y}.txt','w').write(dec(t))
