import calendar
import locale
# Define o idioma
locale.setlocale(locale.LC_ALL,'')

# Cria e exibe o calendário
print(calendar.calendar(2026))