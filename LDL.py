print('''welcome to SEVDA's LDL approach for GP's :D 
      before proceeding please consider obtaining a complete history and 
      make sure you've ruled out all secondary causes of elevated
      LDL 
      ''')
AGE=int(input('patient AGE?'))
if 40 <= AGE <= 75:
    DM = str(input('DM? Y/N    '))
    ACD = str(input('Any atherosclerotic cardiovascular disease? Y/N    '))
    if DM == 'Y':
        if ACD == 'Y':
            print('''start high intensity statin , goal LDL < 55 ,
                  repeat LDL in 4 to 6 weeks. Has it fallen bellow 55?Y/N     ''')
            B = str(input())
            if B == 'Y':
                print('continue therapy at prescribed dosage')
                input()
            else:
                print('''Add another LDL lowering medication like Ezetimibe 10 mg daily,
                      repeat LDL in 4 to 6 weeks. Has it fallen below 55?''')
                A = str(input("Y/N    "))
                if A == 'Y':
                    print ('continue therapy at prescribed dosage')
                    input()
                if B == 'N':
                    print('''add another LDL lowering medication like Bempedoic acid 180 mg daily,
                          repeat LDL in 4 to 6 weeks''') 
                    input()
                      
        if ACD == 'N':
            HTN = str(input('HTN?Y/N    '))
            SMOKING = str(input('SMOKE?Y/N    '))
            OBESITY = str(input('OBESE?Y/N    '))
            ALBUMINURIA = str(input('ALBUMINURIA?Y/N    '))
            if HTN == 'Y' or SMOKING == 'Y' or OBESITY == 'Y' or ALBUMINURIA == 'Y':
                print('''start high intensity statins ; goal LDL < 70 , repeat LDL in 4 to 6 weeks.
                      Has it fallen bellow 70?''')
                B = str(input("Y/N    "))
                if B == 'Y':
                    print ('continue statin at prescribed dosage')
                    input()
                else:
                    print('''add another LDL lowering medication like Ezetimibe 10 mg daily,
                          repeat LDL in 4 to 6 weeks. Has it fallen below 70?''')  
                    A = str(input("Y/N    "))
                    if A == 'Y':
                        print ('continue therapy at prescribed dosage')
                        input()
                    if B == 'N':
                        print('''add another LDL lowering medication like Bempedoic acid 180 mg daily,
                              repeat LDL in 4 to 6 weeks''')
                        input()
            else:
                print('''moderate intensity statins ; goal LDL < 100 , repeat LDL in 4 to 6 weeks.
                      Has it fallen bellow 100?''')
                B = str(input("Y/N    "))
                if B == 'Y':
                    print ('continue therapy at prescribed dosage')
                    input()
                else:
                    print('''switch to high intensity statin
                          repeat LDL in 4 to 6 weeks.Has it fallen bellow 100?''')
                    A = str(input("Y/N    "))
                    if A == 'Y':
                        print ('continue therapy at prescribed dosage')
                        input()
                    if A == 'N':
                        print('''add another LDL lowering medication like Ezetimibe 10 mg daily,
                              repeat LDL in 4 to 6 weeks. Has it fallen bellow 100?''')
                        C = str(input("Y/N    "))
                        if C == 'Y':
                            print ('continue statin at prescribed dosage')
                            input()
                        if C == 'N':
                            print('''add another LDL lowering medication like Bempedoic acid 180 mg daily,
                                  repeat LDL in 4 to 6 weeks''')
                            input()
    elif ACD == 'Y':
        RISK = int(input('very high risk = 1 or high risk = 2? 1/2'))
        if RISK == 1:
            print('''start high intensity stattin , goal LDL < 55 , repeat LDL in 4 to 6 weeks.
                  has it fallen bellow 55?''')
            B = str(input("Y/N    "))
            if B == 'Y':
                print ('continue therapy at prescribed dosage')
                input()
            else:
                print('''add another LDL lowering medication like Ezetimibe 10 mg daily,
                      repeat LDL in 4 to 6 weeks. Has it fallen bellow 55?''')
                A = str(input("Y/N    "))
                if A == 'Y':
                    print ('continue statin at prescribed dosage')
                    input()
                if B == 'N':
                    print('''add another LDL lowering medication like Bempedoic acid 180 mg daily,
                          repeat LDL in 4 to 6 weeks''')
                    input()
        if RISK == 2:  
            print('''start high intensity stattin , goal LDL < 70 , repeat LDL in 4 to 6 weeks.
                  has it fallen bellow 70?''')
            B = str(input("Y/N    "))
            if B == 'Y':
                print ('continue therapy at prescribed dosage')
                input()
            if B == 'N':
                print('''add another LDL lowering medication like Ezetimibe 10 mg daily,
                      repeat LDL in 4 to 6 weeks. Has it fallen bellow 70?''') 
                A = str(input("Y/N    "))
                if A == 'Y':
                    print ('continue therapy at prescribed dosage')
                    input()
                if B == 'N':
                    print('''add another LDL lowering medication like Bempedoic acid 180 mg daily,
                          repeat LDL in 4 to 6 weeks''')
                    input()
                
            
            
    if DM == 'N' and ACD == 'N':
         LDL = int(input('LDL?'))
         if LDL >= 190:
             print('''evaluate the patient for FH . but if FH is absent ,
                  start high intensity statin , goal LDL < 100 .
                  Has it fallen bellow 100?''')
             B = str(input("Y/N    "))
             if B == 'Y':
                 print ('continue statin at prescribed dosage')
                 input()
             else:
                 print('''add another LDL lowering medication like Ezotimibe 10 mg daily,
                       repeat LDL in 4 to 6 weeks''')
                 input()
         if LDL < 190:
             RISK = int(input('calculate the ASCD risk; low=1/moderate=2/high=3/very high=4. 1/2/3/4'))
             if RISK == 1:
                 print('follow recomendations for repeat screening')
                 input()
             if RISK == 2:
                 print(''' if 160<LDL<190 or if the patient has risk factors for
                       cardiovascular disease like metabolic syndrome , CKD with GFR < 60 
                       , ... discuss statin with patient and start moderate intensity statin, 
                       goal LDL < 100''')
                 input()
             if RISK == 3 :
                 print('''start moderate intensity statin , goal LDL < 100 , repeat LDL in 4 to 6 weeks.
                       Has it fallen bellow 100?''')
                 A = str(input("Y/N"))
                 if A == "Y":
                     print('continue moderate intensity statin')
                     input()
                 else:
                     print('''if patient adherence confirmed, switch to high intensity statin,
                                 repeat LDL in 4 to 6 weeks. Has it fallen bellow 100?''')
                     B = str(input("Y/N"))
                     if B == 'Y':
                         print ('continue therapy at prescribed dosage')
                         input()
                     else:
                         print('''add another LDL lowering medication like Ezetimibe 10 mg daily,
                                     repeat LDL in 4 to 6 weeks.Has it fallen below 100?''')
                         A = str(input("Y/N    "))
                         if A == 'Y':
                             print ('continue therapy at prescribed dosage')
                             input()
                         if B == 'N':
                             print('''add another LDL lowering medication like Bempedoic acid 180 mg daily,
                                   repeat LDL in 4 to 6 weeks''') 
                             input()
             if RISK == 4:
                 print('''start high intensity statin, goal LDL < 100 , repeat LDL in 4 to 6 weeks
                       Has it fallen bellow 100?''')
                 B = str(input("Y/N"))
                 if B == 'Y':
                      print ('continue therapy at prescribed dosage')
                      input()
                 else:
                      print('''add another LDL lowering medication like Ezetimibe 10 mg daily,
                            repeat LDL in 4 to 6 weeks''')
                      A = str(input("Y/N    "))
                      if A == 'Y':
                          print ('continue therapy at prescribed dosage')
                          input()
                      if B == 'N':
                          print('''add another LDL lowering medication like Bempedoic acid 180 mg daily,
                                repeat LDL in 4 to 6 weeks''') 
                          input()
                             
            
                   
else:
    print(''''if the patient is already on statin ,it should be continued;
                  otherwise initiating statins in these patients remains
                  controvercical,and they should be referred''')
    input()


        
    

