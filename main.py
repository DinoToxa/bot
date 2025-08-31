# from main import Human
import telebot
import config
import random

class MyBOT:
    def __init__(self, token=config.TOKEN):
        self.bot = telebot.TeleBot(token)
        
        # Список ID разных стикеров
        self.stickers = [
            'CAACAgIAAxkBAAEPOgxoquY8z1KBZ1N-KYjU9viv3G2aLQAC9wEAAhZCawo59nBvtGN_xDYE',
            'CAACAgIAAxkBAAEPSBxos_d1_DjumCO10SJaUrcvrluxiwACh3MAAgbRcEopDcB4zcNkvDYE',
            'CAACAgIAAxkBAAEPSB5os_mFOsl4h9x_isJwhcjLiCHVJQACzDUAAnB8oUpNRXa7pjI-YjYE',
            'CAACAgIAAxkBAAEPSCBos_mjskDqAoL8IJtArdqaqb-KEAACrQEAAladvQqd8EBeCxfVoDYE',
            'CAACAgIAAxkBAAEPSCJos_m22sH-zz5zJ54X3LKMhPE7AQACgh0AAr73YUvVX_kQ1Hj7qjYE'
        ]
                
        @self.bot.message_handler(commands=['start'])
        def message_start(message):
            self.bot.reply_to(message, 'Привет!')
            self.bot.send_message(message.chat.id, 'Напиши /sticker чтобы получить случайный стикер!')
    
    # Метод для отправки случайного стикера
    def send_random_sticker(self, chat_id):
        """Отправляет случайный стикер"""
        try:
            random_sticker = random.choice(self.stickers)
            self.bot.send_sticker(chat_id, random_sticker)
        except Exception as e:
            print(f"Ошибка при отправке стикера: {e}")
            self.bot.send_message(chat_id, "Не удалось отправить стикер ")
    
    def run(self):
        # Добавляем обработчик для команды /sticker
        @self.bot.message_handler(commands=['sticker'])
        def handle_sticker(message):
            self.send_random_sticker(message.chat.id)
            self.bot.send_message(message.chat.id, "Вот случайный стикер! ")
        
        print("Бот запущен! Используйте /start и /sticker")
        self.bot.infinity_polling()

if __name__ == '__main__':
    mybot = MyBOT()
    mybot.run()
