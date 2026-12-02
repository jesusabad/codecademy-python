# -*- coding: utf-8 -*-
# Migrado a Python 3 el 2026-12-02.
# Cambio respecto a la versión anterior (Python 2):
#   - print '...' % (...)  ->  print('...' % (...))
# El resto de la lógica (datetime, formato de fecha) no se ha tocado.
from datetime import datetime

ahora = datetime.now()
print('%s/%s/%s %s:%s:%s' % (ahora.month, ahora.day, ahora.year, ahora.hour, ahora.minute, ahora.second))
