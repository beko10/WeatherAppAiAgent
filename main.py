from dotenv import load_dotenv
from google import genai
from google.genai import types
import os, requests

load_dotenv()
GEM_API_KEY = os.getenv("GEM_API_KEY")
OPEN_WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather_city(city: str, date: str | None = None):
    if not OPEN_WEATHER_API_KEY:
        return {"error": "OPENWEATHER_API_KEY tanımlı değil"}
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPEN_WEATHER_API_KEY}&units=metric&lang=tr"
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
        return {
            "city": city,
            "date": date or "bugün",
            "description": data["weather"][0]["description"],
            "temperature_c": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
        }
    except Exception as e:
        return {"error": f"Hava alınamadı: {e}"}

weather_function_declaration = {
    "name": "get_weather_city",
    "description": "Kullanıcı bir şehrin hava durumunu sorduğunda bu fonksiyonu çağır.",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {"type": "string", "description": "Şehir adı (örn: İstanbul)"},
            "date": {"type": "string", "description": "örn: 'bugün', 'yarın'"},
        },
        "required": ["city"],
    },
}

client = genai.Client(api_key=GEM_API_KEY)

tools = types.Tool(function_declarations=[weather_function_declaration])

config = types.GenerateContentConfig(
    system_instruction=(
        "Sen bir Hava Durumu Asistanısın. Kullanıcı bir şehir için hava sorarsa "
        "'get_weather_city' fonksiyonunu çağır. Örnek Türkçe istekler: "
        "'İstanbul'da hava', 'Ankara için hava', 'İzmir yarın hava'."
    ),
    tools=[tools],
    # Fonksiyon çağrısını zorunlu kıl: (MODEL HER ZAMAN fonksiyon önerecek)
    tool_config=types.ToolConfig(
        function_calling_config=types.FunctionCallingConfig(
            mode="ANY", allowed_function_names=["get_weather_city"]
        )
    ),
)

def ask_gem(query: str):
    resp = client.models.generate_content(
        model="gemini-2.0-flash", 
        contents=query,
        config=config,
    )

    parts = resp.candidates[0].content.parts
    for part in parts:
        if getattr(part, "function_call", None):
            fc = part.function_call
            if fc.name == "get_weather_city":
                result = get_weather_city(
                    city=fc.args.get("city", ""),
                    date=fc.args.get("date", "bugün"),
                )
                return result
    return {"error": "Hava durumu sorusu anlaşılamadı"}

if __name__ == "__main__":
    print("🌤️  Hava Durumu Asistanı")
    print("Çıkmak için 'q' yazın\n")
    while True:
        query = input("Sorunuz: ")
        if query.lower() in ["q", "quit", "exit", "çıkış"]:
            print("Hoşça kal! 👋")
            break
        result = ask_gem(query)
        print("\nCevap:")
        if "error" in result:
            print(f"❌ {result['error']}")
        else:
            print(f"📍 {result['city']} - {result['date']}")
            print(f"🌤️  {result['description']}")
            print(f"🌡️  {result['temperature_c']}°C")
            print(f"💧 Nem: {result['humidity']}%")
        print("\n" + "=" * 50 + "\n")
