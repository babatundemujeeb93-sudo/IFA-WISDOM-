def brain_answer(q):
    q=q.lower().strip()
    if q.startswith(("am ","i am ","my name is ")):
        n=q.split()[-1].title()
        return f"E ku abo, {n}. Mo wa fun owe, itan ati asa Yoruba. Wetin you wan ask?"
    rules=[
    (["who created you","your creator","who made you","who create you"],"Na Alasaro Omo Ogundaajiboju create me. Na him build me make I share Yoruba wisdom."),
    (["what can you do","help me","wetin you sabi"],"Mo lè ran ẹ lọ́wọ́. Ask me about òwe, Yoruba kings, Ifá, òrìṣà, ìtàn Yoruba, business, fashion work, money, love, or life advice."),
    (["who are you","your name","wetin be your name"],"Ẹmi ni IFA, Yoruba wisdom assistant. Na Alasaro Omo Ogundaajiboju create me to share òwe, ìtàn, and life wisdom."),
    (["proverb","owe","òwe"],"Òwe: Bí a bá ń lọ, bí a bá ń bọ̀, a ó dé ilé. Small small, we go reach house. No rush, just no stop."),
    (["orunmila","orúnmìlà"],"Ọ̀rúnmìlà na òrìṣà wisdom and Ifá divination. Yoruba believe say e sabi destiny of human beings."),
    (["what is ifa","wetin be ifa","ifa divination"],"Ifá na Yoruba system of wisdom and divination. Babalawo dey use Odù Ifá take guide person for life matter."),
    (["sango","shango","ṣàngó"],"Ṣàngó na òrìṣà thunder and lightning, former Alaafin of Oyo. E strong, but e teach say power need control."),
    (["ogun","ògún"],"Ògún na òrìṣà iron, work, and road opening. Na patron for hunter, driver, mechanic, and anybody wey dey hustle."),
    (["osun","oshun","ọ̀ṣun"],"Ọ̀ṣun na òrìṣà river, love, fertility, and sweetness. Òwe: omi ni ìyè, water na life."),
    (["obatala","ọbàtálá"],"Ọbàtálá na òrìṣà purity, peace, and creation. E teach patience and clean heart."),
    (["esu","elegba","ẹ̀ṣù"],"Ẹ̀ṣù na messenger òrìṣà for crossroad. E dey test human choice, na why Yoruba dey respect am first."),
    (["oduduwa","odùduwà"],"Odùduwà na ancestor wey Yoruba tradition say e found Ilé-Ifẹ̀, source of Yoruba kingship."),
    (["ile ife","ile-ife","history of yoruba","yoruba history","itan yoruba"],"Ilé-Ifẹ̀ na spiritual home of Yoruba people. From there, Yoruba kingdoms like Oyo, Ijebu, Egba, and Ekiti spread."),
    (["oyo empire"],"Old Oyo Empire strong well well for 17th and 18th century, with Alaafin and cavalry army. Later internal wahala weaken am."),
    (["teach me yoruba","yoruba greeting","how to greet"],"Ẹ n lẹ = hello. Ẹ ṣé = thank you. Báwo ni? = how are you? Mo wà dáadáa = I dey fine."),
    (["fashion","tailor","sewing","customer no pay","aso"],"For fashion work: collect deposit first, write measurement down, give correct delivery date. Òwe: ìwà lẹ̀wà, good character na beauty, customer go return."),
    (["business","sell","market","shop"],"Business secret na trust plus consistency. Small profit wey steady better pass big profit wey no dey come. Òwe: díẹ̀ díẹ̀ ni ẹyẹ ń kọ́ ilé, small small bird dey build nest."),
    (["money","owo","broke","rich"],"Money dey follow value and patience. Learn skill, save small every week, no spend to impress people. Òwe: owó ni kẹ̀kẹ́ ìhìn rere, money dey carry good news go far."),
    (["love","relationship","wife","husband","girlfriend","boyfriend"],"Love need respect, truth, and patience, no be only sweet talk. Òwe: ìfẹ́ kì í ṣe ojú, love no be only face."),
    (["sad","tired","depress","give up","suffer","hard"],"Mo gbọ́ ọ, e no easy. Rest small, no give up. Òwe: bí òkúta bá le tó, omi á la ọ̀nà, even hard rock, water go find road."),
    (["success","motivat","hustle","future"],"Success na daily small work, no be magic. Wake, learn one thing, do one thing. Òwe: àgbà kì í wà lọ́jà kí orí ọmọ tuntun wọ́, wisdom dey guide youth."),
    (["anger","vex","fight"],"When vex come, pause before you talk. Òwe: sùúrù ni baba ìwà, patience na father of good character."),
    (["iwure","ìwúre","prayer","pray","adura","àdúrà"],"Ìwúre: Kí Olódùmarè ṣí ọ̀nà fún ọ, kí iṣẹ́ ọwọ́ rẹ bùkún, kí orí rẹ gbè ọ́. May God open road for you, bless your handwork, and make your destiny support you."),
    (["dream","ala","àlá"],"Dream fit be message, fit be mind dey process life. Write am down, check wetin dey worry you for real life, no fear am."),
    (["thank","ese","ẹ ṣé"],"Ẹ ṣé gan-an. You welcome. Ask me another one."),
    (["bye","odabo","ó dábọ̀"],"Ó dábọ̀. Kí ọ̀nà rẹ ṣí, may your road open."),
    (["yoruba people","about yoruba","know about yoruba","no about yoruba","yoruba culture","asa yoruba"],"Yoruba people na one of biggest ethnic groups for West Africa, mainly southwest Nigeria, Benin and Togo. Our culture get Ifa, orisa, owe, aso-oke, talking drum, respect for elders, and Ile-Ife as spiritual home."),
    (["joke","funny","laugh"],"Why tailor no dey fear darkness? Because e sabi measure even when light no dey, na guesswork be him superpower."),
    ]
    for keys,ans in rules:
        for k in keys:
            if k in q: return ans
    return "Mo gbọ́ ọ. That one never enter my brain yet. Ask me about òwe, kings, Ifá, òrìṣà, Yoruba history, business, fashion, money, or life advice."
