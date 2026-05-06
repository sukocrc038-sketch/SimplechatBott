import nltk
nltk.download('punkt')

from nltk.chat.util import Chat, reflections

pairs = [
    [r"merhaba|selam",
     ["Merhaba!", "Selam! Nasılsın?"]],

    [r"nasılsın ?",
     ["İyiyim, sen nasılsın?", "Gayet iyiyim 😄"]],

    [r"adın ne ?",
     ["Ben NLTK ile yapılmış bir chatbotum 🤖"]],

    [r"benim adım (.*)",
     ["Memnun oldum %1", "Tanıştığımıza sevindim %1"]],

    [r"çık",
     ["Görüşürüz!", "Hoşçakal!"]]
]

chatbot = Chat(pairs, reflections)

print("Chatbot başlatıldı (çık yazınca kapanır)")

chatbot.converse()

