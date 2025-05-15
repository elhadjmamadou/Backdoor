# SOCKEET RESEAU : SERVEUR
# 
# SOCKET
#   bind(ip, port) 127.0.0.1 -> localhost
#   listen()
#   accept -> socket_/ (ip, port)
#   close 
#    

import socket


HOST_IP = ""
HOST_PORT = 32000
MAX_DATA_SIZE = 1024

def socket_receive_all_data(socket_p, data_len):
  current_data_len  = 0
  total_data = None
  #print("socket_receive_all_data len : ", data_len)
  while current_data_len < data_len:
    chunk_len = data_len - current_data_len
    if chunk_len > MAX_DATA_SIZE:
      chunk_len = MAX_DATA_SIZE
    data = socket_p.recv(chunk_len)
    #print("  len : ", len(data))
    if not data:
      return None
    if not total_data:
      total_data = data
    else:
      total_data += data
    current_data_len += len(data)
    #print(" tatal len : ", current_data_len, "/", data_len)
  return total_data

def socket_send_commande_and_receive_all_data(socket_p, command):
  if not command:
    return None

  socket_p.sendall(command.encode())
  header_data = socket_receive_all_data(socket_p, 13)
  longueur_data = int(header_data.decode())

  data_recues = socket_receive_all_data(socket_p, longueur_data)

  return data_recues

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((HOST_IP, HOST_PORT)) 
s.listen()

print(f"Serveur en attente de connexion sur {HOST_IP}: port {HOST_PORT}...")
connexion_socket, client_adresse = s.accept()
print(f"Connexion de {client_adresse} établie !")

dl_fielname = None

while True:
  infos_data = socket_send_commande_and_receive_all_data(connexion_socket, "infos")
  if not infos_data:
    break
  commande = input(client_adresse[0] + ":" + str(client_adresse[1]) + " " + infos_data.decode() + " > ")

  commande_split = commande.split(" ") 
  if len(commande_split) == 2 and commande_split[0] == "dl":
    dl_fielname = commande_split[1]
  elif len(commande_split) == 2 and commande_split[0] == "capture":
    dl_fielname = commande_split[1] + ".png"

  data_recues = socket_send_commande_and_receive_all_data(connexion_socket, commande)
  
  if not data_recues:
    break
  if dl_fielname:
    if len(data_recues) == 1 and data_recues == b" ":
      print("Erreur ce fichier : ", dl_fielname, "n'existe pas ")
    else:
      f = open(dl_fielname, "wb")
      f.write(data_recues)
      f.close()
      print("fichier : ", dl_fielname, "telechargé.")
    dl_fielname = None
  else:
    print(data_recues.decode())

s.close()
connexion_socket.close()