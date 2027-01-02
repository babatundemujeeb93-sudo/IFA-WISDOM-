from brain import brain_answer

def local_answer(prompt):
    q=prompt.lower()
    kings={"oni":"Ooni of Ife na Oba Adeyeye Enitan Ogunwusi Ojaja II.","oba ife":"Ooni of Ife na Oba Adeyeye Enitan Ogunwusi Ojaja II.","ooni":"Ooni of Ife na Oba Adeyeye Enitan Ogunwusi Ojaja II.","alafin":"Alaafin of Oyo na Oba Abimbola Akeem Owoade I.","alaafin":"Alaafin of Oyo na Oba Abimbola Akeem Owoade I.","olubadan":"Olubadan of Ibadanland na Oba Rashidi Adewolu Ladoja.","alake":"Alake of Egbaland na Oba Adedotun Aremu Gbadebo III.","awujale":"Awujale stool vacant now. Late Awujale na Oba Sikiru Kayode Adetona, wey die July 2025.","oba of lagos":"Oba of Lagos na Oba Rilwan Babatunde Akiolu.","akarigbo":"Akarigbo of Remoland na Oba Babatunde Adewale Ajayi.","soun":"Soun of Ogbomosoland na Oba Ghandi Afolabi Olaoye.","owa obokun":"Owa Obokun of Ijesaland na Oba Clement Adesuyi Haastrup.","ewi":"Ewi of Ado-Ekiti na Oba Rufus Adeyemo Adejugbe Aladesanmi III.","deji":"Deji of Akure na Oba Aladetoyinbo Ogunlade Aladelusi Odundun II.","osemawe":"Osemawe of Ondo na Oba Adesimbo Victor Kiladejo.","olowo":"Olowo of Owo na Oba Ajibade Gbadegesin Ogunoye III.","olowu":"Olowu of Owu, Abeokuta na Oba Saka Adelola Matemilola.","olu of ilaro":"Olu of Ilaro na Oba Kehinde Gbadewole Olugbenle.","olota":"Olota of Ota na Oba Abdulkabir Adeyemi Obalanlege.","orangun of oke-ila":"Orangun of Oke-Ila na Oba Adedokun Omoniyi Abolarin.","orangun":"Orangun of Ila na Oba Abdulwahab Oyedotun.","oluwo":"Oluwo of Iwo na Oba Abdulrasheed Adewale Akanbi.","ataoja":"Ataoja of Osogbo na Oba Jimoh Oyetunji Olanipekun.","aseyin":"Aseyin of Iseyin na Oba Sefiu Adeyeri.","ogoga":"Ogoga of Ikere-Ekiti na Oba Samuel Adejimi Adu-Alagbado.","ajero":"Ajero of Ijero-Ekiti na Oba Joseph Adebayo Adewole.","ayangburen":"Ayangburen of Ikorodu na Oba Kabiru Adewale Shotobi.","elegushi":"Elegushi of Ikate-Elegushi na Oba Saheed Ademola Elegushi.","oniru":"Oniru of Iru Land na Oba Abdulwasiu Omogbolahan Lawal.","elekole":"Elekole of Ikole-Ekiti na Oba Adewumi Ajibade Fasiku.","alaaye":"Alaaye of Efon na Oba Emmanuel Adesanya Aladejare.","oore":"Oore of Otun-Ekiti na Oba Adekunle Adeagbo.","olugbo":"Olugbo of Ugbo na Oba Frederick Obateru Akinruntan.","yoruba king":"Major Yoruba kings: Ooni, Alaafin, Olubadan, Alake, Awujale, Oba of Lagos, Akarigbo, Soun, Owa Obokun, Ewi, Deji, Osemawe, Olowo. Ask me any one.","kings":"Major Yoruba kings: Ooni, Alaafin, Olubadan, Alake, Awujale, Oba of Lagos, Akarigbo, Soun, Owa Obokun, Ewi, Deji, Osemawe, Olowo. Ask me any one."}
    for k,v in kings.items():
        if k in q: return v
    if "who created" in q or "your creator" in q or "who made you" in q:
        return "Na Alasaro Omo Ogundaajiboju create me, Ifa Yoruba wisdom assistant. Wetin you wan ask me?"
    if q.strip() in ("hello","hi","hello ifa","hi ifa","e ku ise"):
        return "E ku abo, welcome. Mo wa fun owe, itan ati asa Yoruba. Wetin you wan ask?"
    return None
import time
import json, urllib.request
import streamlit as st

st.set_page_config(page_title="IFA Wisdom", page_icon="🪔")
st.title("🪔 IFA Wisdom")
st.caption("Ask about Ifa, Odu, proverbs and Yoruba wisdom.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

prompt = st.chat_input("Ask your question...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    reply = local_answer(prompt)
    if not reply: reply=brain_answer(prompt)
    if not reply:
        system = """You are IFA, Yoruba wisdom assistant created by Alasaro Omo Ogundaajiboju. Answer short, maximum 4 lines. Simple English or Pidgin, add Yoruba proverb when it fits. Never repeat question. No markdown, no stars. Direct answer only, do not explain unless user asks explain. Always end with one short follow-up question. If greeting with name, welcome him by name. If no sure about current news, say you no sure, no invent. Kings: Ooni of Ife Oba Adeyeye Enitan Ogunwusi Ojaja II. Alaafin of Oyo Oba Abimbola Akeem Owoade I, 46th, crowned 2025. Olubadan Oba Rashidi Adewolu Ladoja. Alake Oba Adedotun Aremu Gbadebo III. Oba of Lagos Oba Rilwan Akiolu I. Soun Oba Ghandi Afolabi Olaoye. Oluwo Oba Abdulrasheed Adewale Akanbi. Deji Oba Aladetoyinbo Aladelusi. Ewi Oba Rufus Adeyemo Adejugbe. Owa Obokun Oba Clement Adesuyi Haastrup. Akarigbo Oba Babatunde Adewale Ajayi. Olu of Ilaro Oba Kehinde Gbadewole Olugbenle. Awujale stool vacant after Oba Sikiru Kayode Adetona."""
        history = "\n".join(f'{m["role"]}: {m["content"]}' for m in st.session_state.messages)
        body = json.dumps({"contents": [{"parts": [{"text": system + "\n\n" + history}]}]}).encode()
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-lite:generateContent?key=" + st.secrets["GEMINI_API_KEY"]
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
        with st.chat_message("assistant"):
            with st.spinner("Consulting wisdom..."):
                for attempt in range(1):
                    for attempt in range(1):
                        try:
                            with urllib.request.urlopen(req) as r:
                                data = json.load(r)
                            reply = data["candidates"][0]["content"]["parts"][0]["text"]
                            break
                            break
                        except Exception as e:
                            reply = "Mo gbo o. Ask me about owe, itan, or Yoruba culture. Wetin you wan ask?"
        st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"): st.write(reply)
