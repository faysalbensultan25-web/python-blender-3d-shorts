import asyncio
import edge_tts

# % এর বদলে Hz ব্যবহার করা হয়েছে
DIALOGUES = [
    ("01_dadaji", "hi-IN-MadhurNeural", "-15Hz", "बेटा शेरू जरा ₹500 देना।"),
    ("02_sheru",  "hi-IN-MadhurNeural", "+0Hz",  "क्या पिताजी, अरबपति के बाप होकर ₹500 मांग रहे हैं?"),
    ("03_kid",    "hi-IN-SwaraNeural",  "+25Hz", "दादू, आपके पास खुद का कुछ नहीं है क्या?"),
    ("04_dadaji", "hi-IN-MadhurNeural", "-15Hz", "है ना पोते, थोड़ी सी जमीन है मेरी।"),
    ("05_sheru",  "hi-IN-MadhurNeural", "+0Hz",  "कितनी है पिताजी? दो बीघा या चार बीघा?"),
    ("06_dadaji", "hi-IN-MadhurNeural", "-15Hz", "चल बेटा, तुझे अपनी जमीन दिखाता हूं।"),
    ("07_sheru",  "hi-IN-MadhurNeural", "+0Hz",  "पिताजी, छोटी सी जमीन देखने हेलीकॉप्टर से कौन जाता है? पैदल जाएगा तो?"),
    ("08_dadaji", "hi-IN-MadhurNeural", "-15Hz", "महीनों लग जाएगा बेटा।"),
    ("09_sheru",  "hi-IN-MadhurNeural", "+0Hz",  "अरे पापा, नीचे तो पूरा सोने और हीरे से बना शहर है! पिताजी, इसमें आपकी जमीन कहां है?"),
    ("10_dadaji", "hi-IN-MadhurNeural", "-15Hz", "जहां से समुंदर शुरू हुआ था और जहां तक तेरी नजर जा रही है, सब तेरे बाप का है।"),
    ("11_kid",    "hi-IN-SwaraNeural",  "+25Hz", "दादू, फिर आप पापा से ₹500 क्यों मांग रहे थे?"),
    ("12_dadaji", "hi-IN-MadhurNeural", "-15Hz", "देख रहा था मेरा अरबपति बेटा 500 देता है या नहीं। रख ले बेटा, अब तेरी हालत देख मुझे ही तरस आ गया।")
]

async def main():
    for name, voice, pitch, text in DIALOGUES:
        communicate = edge_tts.Communicate(text, voice, pitch=pitch)
        await communicate.save(f"{name}.mp3")
        print(f"Generated: {name}.mp3")

if __name__ == "__main__":
    asyncio.run(main())
