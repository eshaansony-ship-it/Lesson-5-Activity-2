costprice = int(input("enter the cp:"))
sellingprice = int(input("enter the sp:"))

if sellingprice > costprice:
    print("profit")
    profit=sellingprice - costprice
    print("Profit earned",profit)
else:
    print("Loss")
    loss=costprice - sellingprice
    print("Loss incurred", loss)