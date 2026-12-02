from datetime import datetime, timedelta
from app.consumo_agua.consumo_agua import clasificador

ayer = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')

clasificador('2026-03-02', '2026-03-11')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-03-12', '2026-03-21')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-03-22', '2026-03-31')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-04-01', '2026-04-10')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-04-11', '2026-04-20')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-04-21', '2026-04-30')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-05-01', '2026-05-10')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-05-11', '2026-05-20')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-05-21', '2026-05-30')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-05-31', '2026-06-09')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-06-10', '2026-06-19')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-06-20', '2026-06-29')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-06-30', '2026-07-09')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-07-10', '2026-07-19')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-07-20', '2026-07-29')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-07-30', '2026-08-08')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-08-09', '2026-08-18')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-08-19', '2026-08-28')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-08-29', '2026-09-07')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-09-08', '2026-09-17')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-09-18', '2026-09-27')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-09-28', '2026-10-07')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-10-08', '2026-10-17')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-10-18', '2026-10-27')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-10-28', '2026-11-06')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-11-07', '2026-11-16')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-11-17', '2026-11-26')
input('Descanso. Presiona Enter para continuar...')

clasificador('2026-11-27', '2026-11-30')
input('Descanso. Presiona Enter para continuar...')

# clasificador(ayer, ayer)