import redis

# Redis sunucusuna bağlanma
r = redis.Redis(host='localhost', port=6379, db=0)

# Bir anahtar ve değeri ayarlama
r.set('anahtar', 'deger')

# Değeri okuma
print(r.get('anahtar').decode('utf-8'))
