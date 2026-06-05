while True:
 print ("Olá, para se cadastrar como cliente responda as informações:")
 nome= input (" Digite seu nome: ")
 email= input (" Agora digite seu email: ")
 while "@" not in email:
  print (" O email precisa ter um @ ")
  email= input(" Digite novamente: ")
  if "@" in email:
   print (" Email validado! Agora digite sua idade abaixo")
 idade= int (input("Informe sua idade: "))
 if idade <18:
   print (" Você precisa ser maior de idade para realizar o cadastro") 
   print(" Tente novamente. Reiniciaremos seu cadastro...") 
   print()
   continue
 if idade >= 18:
   print ("Aprovado! Seu cadastro está quase completo")
 print ("Agora você receberá uma classificação")
 renda= float(input("Informe sua renda: "))
 if renda <= 2000: 
  print(" Completando cadastro...")
  print()
  print("Parabéns!Você foi classificado como cliente Standart")
 elif renda <= 7000:
  print(" Completando cadastro...") 
  print()
  print("Parabéns! Você foi classificado como cliente Premium!")
 else: 
  print(" Completando cadastro...")
  print()
  print ("Parabéns! Você foi classificado como cliente VIP!")
 break