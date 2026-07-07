import mysql.connector as mysql
mycon=mysql.connect(host="localhost", user="root", passwd="suryansh", database="suryansh")
if mycon.is_connected():
    print("succesful")
mycursor=mycon.cursor()

while True:
        print("""   
        1.     Admin
        2.     Customer
        3.     Exit
    """)
        ch=int(input("Enter your choice: "))
        if (ch==1):
            loop2='y'
            while(loop2=='y' or loop2=='Y'):
                print("-------------Welcome to the carshop ADMINISTRATOR!!!!!!!-------------")
                print("""
        1.     Show all records
        2.     Delete a record
        3.     Update a record
        4.     Log out
        """)
                
                ch=int(input("Enter your choice: "))
                if(ch==1):
                    mycursor.execute("select * from carinvoice")
                    print("carid    custnm     Mobno     price     ")
                    for i in mycursor:
                        t_id,t_name,t_type,t_company,t_carname=i
                        print(f"{t_id}     {t_name}     {t_type}     {t_company}     {t_carname}")
                elif(ch==2):
                    loop='y'
                    while(loop=='y' or loop=='Y'):
                        carid=int(input("Enter product code: "))
                        mycursor.execute("delete from carinvoice where carid='"+str(carid)+"'")
                        mycon.commit()
                        loop=input("DO you want to enter more items(y/n)? ")
                    loop2=input("Do you want to continue in ADMINISTRATOR (y/n)?  ")
                elif(ch==3):
                    loop='y'
                    while(loop=='y' or loop=='Y'):
                        carid=int(input("Enter the car Identification number: "))
                        custnm=input("Enter customer name: ")
                        mobno=input("Enter mobile number: ")
                        amt=input("Enter amount to be paid by customer: ")
                        mycursor.execute("update carinvoice set custnm='"+str(custnm)+"',mobno='"+str(mobno)+"',amt='"+str(amt)+"'where carid="+str(carid)+"")
                        mycon.commit()
                        loop=input("DO you want to enter more items(y/n)?  ")
                    loop2=input("Do you want to continue in ADMINISTRATOR (y/n)?  ")            
                elif(ch==4):
                        break
        elif(ch==2):
            
            def hatchback():
                Maruti_Swift="i"
                Maruti_Baleno="ii"
                Maruti_Alto="iii"
                Tata_TIago="iv"
                Tata_Altroz="v"
                Tata_TIago_ev="vi"
                Hyundai_I20="vii"
                p1='5.99L'
                p2='6.61L'
                p3='3.50L'
                p4='5.60L'
                p5='6.60L'
                p6='8.69L'
                p7='6.99L'
                i=print("i.     Maruti_Swift       -",p1,"/-")
                ii=print("ii.    Maruti_Baleno      -",p2,"/-")
                iii=print("iii.   Maruti_Alto        -",p3,"/-")
                iv=print("iv.    Tata_TIago         -",p4,"/-")
                v=print("v.     Tata_Altroz        -",p5,"/-")
                vi=print("vi.    Tata_TIago_ev      -",p6,"/-")
                vii=print("vii.   Hyundai_I20        -",p7,"/-")
                global la1
                print(" ")
                q=input(" Which car would you like to buy(enter the option)?? ")
                la1={"i":['5.5L','Maruti_Swift'],"ii":['6.0L','Maruti_Baleno'],"iii":['3.50L','Maruti_Alto'],"iv":['5.60L','Tata_TIago'],"v":['6.60L','Tata_Altroz'],"vi":['8.69L','Tata_TIago_ev'],"vii":['6.99L','Hyundai_I20']}
                amt.append(la1[q][0])
                items[la1[q][1]]=1
                items1.append(la1[q][1])
                l1[la1[q][1]]=[la1[q][0]]
            def sedan():
                Maruti_Dzire="i"
                Maruti_Ciaz="ii"
                Tata_Tigor="iii"
                Hyundai_Verna="iv"
                Hyundai_Aura="v"
                Honda_City="vi"
                Honda_Amaze="vii"
                p1='₹6.51L'
                p2='₹9.30L'
                p3='₹6.30L'
                p4='₹10.96L'
                p5='₹6.44L'
                p6='₹11.63L'
                p7='₹7.10L'
                i=print("i.    Maruti_Dzire   -",p1,"/-")
                ii=print("ii.   Maruti_Ciaz    -",p2,"/-")
                iii=print("iii.  Tata_Tigor     -",p3,"/-")
                iv=print("iv.   Hyundai_Verna  -",p4,"/-")
                v=print("v.    Hyundai_Aura   -",p5,"/-")
                vi=print("vi.   Honda_City     -",p6,"/-")
                vii=print("vii.  Honda_Amaze    -",p7,"/-")
                global lb1,q2
                print(" ")
                q=input(" Which car would you like to buy(enter the option)?? ")
                lb1={"i":['6.51L','Maruti_Dzire'],"ii":['9.30L','Maruti_Ciaz'],"iii":['6.30L','Tata_Tigor'],"iv":['10.96L','Hyundai_Verna'],"v":['6.44L','Hyundai_Aura'],"vi":['11.63L','Honda_City'],"vii":['7.10L','Honda_Amaze']}
                amt.append(lb1[q][0])
                items[lb1[q][1]]=1
                items1.append(lb1[q][1])
                l2[lb1[q][1]]=[lb1[q][0]]
                print(" ")
                print(" ")
            def suv():
                Maruti_Brezza="i"
                Maruti_FRONX="ii"
                Maruti_Jimmy="iii"
                Tata_Nexon="iv"
                Tata_Harrier="v"
                Hyundai_Creta="vi"
                Hyundai_verna="vii"
                p1='8.21L'
                p2='7.46L'
                p3='12.74L'
                p4='8.10L'
                p5='15.20L'
                p6='10.87L'
                p7='10.96L'
                i=print("i.    Maruti_Brezza    -",p1,"/-")
                ii=print("ii.   Maruti_FRONX     -",p2,"/-")
                iii=print("iii.  Maruti_Jimmy     -",p3,"/-")
                iv=print("iv.   Tata_Nexon       -",p4,"/-")
                v=print("v.    Tata_Harrier     -",p5,"/-")
                vi=print("vi.   Hyundai_Creta    -",p6,"/-")
                vii=print("vii.  Hyundai_verna    -",p7,"/-")
                global lc1,q3
                print(" ")
                q=input(" Which car would you like to buy(enter the option)?? ")
                lc1={"i":['8.21L','Maruti_Brezza'],"ii":['7.46L','Maruti_FRONX'],"iii":['12.74L','Maruti_Jimmy'],"iv":['8.10L','Tata_Nexon'],"v":['15.20L','Tata_Harrier'],"vi":['10.87L','Hyundai_Creta'],"vii":['10.96L','Hyundai_verna']}
                amt.append(lc1[q][0])
                items[lc1[q][1]]=1
                items1.append(lc1[q][1])
                l3[lc1[q][1]]=[lc1[q][0]]
                print(" ")
                print(" ")
            def coupe():
                BMW_Z4="i"
                BMW_M2="ii"
                Audi_RS5="iii"
                Audi_S5="iv"
                Aston_Martin_DB12="v"
                Aston_Martin_Vantage="vi"
                p1='89.30L'
                p2='98.00L'
                p3='1.13CR'
                p4='75.74L'
                p5='4.59CR'
                p6='3.50CR'
                i=print("i.    BMW_Z4                  -",p1,"/-")
                ii=print("ii.   BMW_M2                  -",p2,"/-")
                iii=print("iii.  Audi_RS5                -",p3,"/-")
                iv=print("iv.   Audi_S5                 -",p4,"/-")
                v=print("v.    Aston_Martin_DB12       -",p5,"/-")
                vi=print("vi.   Aston_Martin_Vantage    -",p6,"/-")
                global ld1,q
                print(" ")
                q=input(" Which car would you like to buy(enter the option)?? ")
                ld1={"i":['89.30L','BMW_Z4'],"ii":['98.00L','BMW_M2'],"iii":['1.13CR','Audi_RS5'],"iv":['75.74L','Audi_S5'],"v":['4.59CR','Aston_Martin_DB12'],"vi":['3.50CR','Aston_Martin_Vantage']}
                amt.append(ld1[q][0])
                items[ld1[q][1]]=1
                items1.append(ld1[q][1])
                l4[ld1[q][1]]=[ld1[q][0]]
                print(" ")
                print(" ")
            def sports():
                Chevrolet_Corvette="i"
                Chevrolet_Camaro="ii"
                Ford_Mustang="iii"
                Mazda_MX="iv"
                Mclaren_Artura="v"
                p1='50.00L'
                p2='60.00L'
                p3='74.61L'
                p4='38.74L'
                p5='5.10CR'
                i=print("i.    Chevrolet_Corvette  -",p1,"/-")
                ii=print("ii.   Chevrolet_Camaro    -",p2,"/-")
                iii=print("iii.  Ford_Mustang        -",p3,"/-")
                iv=print("iv.   Mazda_MX            -",p4,"/-")
                v=print("v.    Mclaren_Artura      -",p5,"/-")
                global le1,q
                print(" ")
                q=input(" Which car would you like to buy(enter the option)?? ")
                le1={"i":['50.00L','Chevrolet_Corvette'],"ii":['60.00L','Chevrolet_Camaro'],"iii":['74.61L','Ford_Mustang'],"iv":['38.74L','Mazda_MX'],"v":['5.10CR','Mclaren_Artura']}
                amt.append(le1[q][0])
                items[le1[q][1]]=1
                items1.append(le1[q][1])
                l5[le1[q][1]]=[le1[q][0]]
                print(" ")
                print(" ")

            print(" ######    This is Suryansh's Carshop     ######")
            print("")
            print(" ######             Welcome               ######")
            print("")
            print(" Here, we have multiple types of cars for you to show")
            print("")
            print("a.       Hatchback")
            print("b.       Sedan")
            print("c.       SUV")
            print("d.       Coupe")
            print("e.       Sports")
            Hatchback="a"
            Sedan="b"
            SUV="c"
            Coupe="d"
            Sports="e"
            amt=[]
            l1={}
            l2={}
            l3={}
            l4={}
            l5={}
            items={}
            items1=[]
            Hatchback="a"
            Sedan="b"
            SUV="c"
            Coupe="d"
            Sports="e"
            print(" ")
            y=input(" Enter the option of the type of car you want us to show: ")
            print(" ")
            
            if y=="a":
                hatchback()
            elif y=="b":
                sedan()
            elif y=="c":
                suv()
            elif y=="d":
                coupe()
            elif y=="e":
                sports()

            print(" ")
            print(" ")
            o=int(input(" # Enter Customer Identification: "))
            y=input(" # Enter Customer's Mobile Number: ")
            z=input(" # Enter Customer's Name: ")
            i=print("i.    Debit Card")
            ii=print("ii.    Credit Card")
            iii=print("iii.    Car loan")
            iv=print("iv.    Car Finance")
            v=print("v.    Cash")
            vi=print("vi.    On Lease")
            dpymt={"i":['Debit Card'],"ii":['Credit Card'],"iii":['Car loan'],"iv":['Car Finance'],"v":['Cash'],"vi":['On Lease']}
            DebitCard="i"
            CreditCard="ii"
            Car_loan="iii"
            Car_Finance="iv"
            Cash="v"
            On_Lease="vi"
            print(" ")
            payment=input(" Enter the payment method by the customer: ")
            print(" ")
            s=""
            P=len(amt)
            for r in range(0,P):
                s=str(amt[r])
            print("# Customer_ID            - ",o)
            print("# Customer Name          - ",z)
            print("# Mobile Number          - ",y)
            print("# Vehicle requested      -  ",items)
            print("# Amount to be payed  =  Rs.",s)
            print("# Payment Method         - ",dpymt[payment][0]," ")
            print(" ## Thank You For Choosing Our Dealership ##")
            print(" ##   Please Visit Again   ##")
            m=len(items1)
            mycursor.execute("insert into carinvoice values("+str(o)+",'"+str(z)+"','"+str(y)+"','"+str(s)+"','"+str(items1[0])+"')")
            mycon.commit()
        elif (ch==3):
            break
