#total bill(include tax and tip)

service_1 = float(input("Type your total cost:"))
                  
extra_service = float(input("Type your extra service (if nothing else type 0)"))

                      
the_total_bill_bt = float(service_1 + extra_service)
                      
the_total_bill_at = the_total_bill_bt*1.13

                      
tip = float(input("type your tip (10%/20%/35%)"))
tip_amount = the_total_bill_bt * (tip/100)

total = the_total_bill_at + tip_amount
            
print(f"Your total bill after tax and tip is {total} dollars, thank you for used service")
