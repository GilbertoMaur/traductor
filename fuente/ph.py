import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path())
try: EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
except Exception as e: print(e)
from phonemizer import phonemize
if __name__=="__main__":
    print(phonemize(["Können Sie mir bitte helfen?","Ich möchte die Rechnung.","Entschuldigung, wo ist die nächste Apotheke?","Straßenbahn zwanzig Euro"],language="de",with_stress=True,preserve_punctuation=True))
    print(phonemize(["Can you help me please?","Where is the bathroom?","Thursday three churches"],language="en-us",with_stress=True,preserve_punctuation=True))
