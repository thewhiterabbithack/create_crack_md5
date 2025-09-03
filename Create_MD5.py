#!/usr/bin/env python3

import hashlib

texto = input('Dime el texto que quieres hashear: ')

def crear_hash_md5():
    objeto_hash = hashlib.sha256()
    objeto_hash.update(texto.encode('utf-8'))
    hash_hex = objeto_hash.hexdigest()
    print (hash_hex)

crear_hash_md5()
