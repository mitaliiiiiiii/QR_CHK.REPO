import qrcode
# taking input as upi id

upi_id = input("Enter your upi id= ")

# upi://pay?pa=UPI_ID&Pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE
phonepe_url = f'upi://pay?pa={upi_id}&Pn=Recepient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&Pn=Recepien%&20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&Pn=Recepien%20Name&mc=1234'


# create qrcode for each payment method\
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_qr = qrcode.make(google_pay_url)

# save the qrcode to image file
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
google_qr.save('google_qr.png')


# display qrcode of each payment
phonepe_qr.show()
paytm_qr.show()
google_qr.show()
