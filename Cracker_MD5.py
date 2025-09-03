#!/usr/bin/env python3

import hashlib
import os

hash_objetivo = input('Introduce el hash: ')
wordlist = input('Dime la ruta del wordlist: ')

def crackea_hash():
    
        with open(wordlist, 'r') as f:
            for palabra in f:
                palabra = palabra.strip()
                hash_palabra = hashlib.sha256(palabra.encode()).hexdigest()
                if hash_palabra == hash_objetivo:
                    print (f'Contraseña encontrada: {palabra}')
                    return
            print ('No se encontrado la contraseña en el diccionario.')
                


crackea_hash()
            


