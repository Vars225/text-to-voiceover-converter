import edge_tts
import asyncio

# Mee Script (Hinglish lo)
TEXT = """
Socha hai kabhi? Ek simple sa commercial space, ban sakta hai Future ka Hotspot?
Jahan customers sirf rukenge nahi... wo Recharge karenge. Gaadi bhi, aur khud bhi. 
Double Business!!!
Apne hotel ya dhaba ko banaiye next-gen EV Hub. Ye sirf trend nahi, smart business hai!
Aur sabse best baat? Zero Investment Options! 
Ise lagane ke liye aapke jeb se ek rupay bhi nikaalne ki jarurat nahi hai. 
And isi ke saath saath, PlugTrail apna profit bhi apke saath share karta hai.
Aaj hi upgrade karein PlugTrail Power ke saath. Call now.
"""

VOICE = "hi-IN-MadhurNeural"
OUTPUT_FILE = "plugtrail_ad_fast.mp3"

async def main():
    print(f"Generating Audio using {VOICE} with increased speed...")
    
    # CHANGE IS HERE: rate parameter add chesanu
    # "+25%" ante normal speed kante 25% fast ga untundi. 
    # Meeku inka fast kavalante "+50%" pettukovachu.
    communicate = edge_tts.Communicate(TEXT, VOICE, rate="+25%") 
    
    await communicate.save(OUTPUT_FILE)
    print(f"Success! File saved as: {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())