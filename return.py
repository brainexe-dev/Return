def is_eligible(days):
  return days<=7
if __name__ == '__main__':
  cname = input('Customer names:')
  product = input('Product names:')
  days = int(input(days since delivery:'))
  print('Customer:',cname)
  print('Product:',product)
if is_eligible(days)
  print('Return status:' , eligible)
else:
  print('Return status:', not eligible)  
