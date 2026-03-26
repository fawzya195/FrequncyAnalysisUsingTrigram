import collections

# أشهر الـ trigrams في اللغة الإنجليزية، هنستخدمها للمقارنة
ENGLISH_TRIGRAMS = [
    "the", "and", "ing", "ion", "ent", "ati", "for", "her",
    "ter", "hat", "thi", "nth", "int", "ere", "tio", "his",
    "tin", "fth", "rea", "ith"
]

# دالة فك التشفير بـ Caesar بناءً على key معين
def decrypt_caesar(ciphertext, key):
    # قائمة فاضية هنحط فيها الحروف المفكوكة
    result = []
    # بنلف على كل حرف في النص بعد ما نحوله لـ lowercase
    for ch in ciphertext.lower():
        # لو الحرف أبجدي نفكه
        if ch.isalpha():
            # بنطرح الـ key ونعمل mod 26 عشان يدور على الأبجدية
            result.append(chr((ord(ch) - ord('a') - key) % 26 + ord('a')))
        # لو مش حرف (مسافة، علامة ترقيم) نسيبه زي ما هو
        else:
            result.append(ch)
    # بنحول اللستة لـ string ونرجعها
    return ''.join(result)

# دالة بتقيّم جودة النص المفكوك — كلما الـ score أعلى كلما النص أقرب للإنجليزي
def score_text(text):
    # بنشيل أي حاجة مش حرف ونحول لـ lowercase
    text_filtered = ''.join(filter(str.isalpha, text)).lower()
    # بنستخرج كل الـ trigrams الممكنة من النص
    trigrams = [text_filtered[i:i+3] for i in range(len(text_filtered) - 2)]
    # بنعد كام trigram من النص موجودة في لستة الـ trigrams الإنجليزية
    return sum(1 for tg in trigrams if tg in ENGLISH_TRIGRAMS)

# الدالة الرئيسية اللي بتحلل الـ ciphertext وترجع النص المفكوك
def trigram_frequency_analysis(ciphertext):
    # بنشيل أي حاجة مش حرف ونحول لـ lowercase
    ciphertext_filtered = ''.join(filter(str.isalpha, ciphertext)).lower()

    # بنستخرج كل الـ trigrams الممكنة من الـ ciphertext
    trigrams = [ciphertext_filtered[i:i+3] for i in range(len(ciphertext_filtered) - 2)]
    # بنعمل counter لتكرار كل trigram
    trigram_freq = collections.Counter(trigrams)
    # بنرتب الـ trigrams تنازلياً حسب التكرار
    sorted_trigrams = trigram_freq.most_common()

    print("=== Top 10 Trigram Frequencies in Ciphertext ===")
    # بنطبع أعلى 10 trigrams في الـ ciphertext
    for tg, freq in sorted_trigrams[:10]:
        print(f"  {tg}: {freq}")

    # متغيرات هنحفظ فيها أفضل نتيجة لحد دلوقتي
    best_key = None
    best_decryption = None
    best_score = -1

    # بنلف على أعلى 10 trigrams في الـ ciphertext
    for cipher_trigram, _ in sorted_trigrams[:10]:
        # بنجرب كل trigram إنجليزية معروفة
        for eng_trigram in ENGLISH_TRIGRAMS[:10]:
            # بنحسب الـ key من الحرف الأول
            key  = (ord(cipher_trigram[0]) - ord(eng_trigram[0])) % 26
            # بنحسب الـ key من الحرف التاني
            key2 = (ord(cipher_trigram[1]) - ord(eng_trigram[1])) % 26
            # بنحسب الـ key من الحرف التالت
            key3 = (ord(cipher_trigram[2]) - ord(eng_trigram[2])) % 26

            # لو الـ 3 keys مختلفين يبقى مش Caesar shift ونعدي
            if key != key2 or key != key3:
                continue

            # لو الـ key consistent نفك التشفير بيه
            decrypted = decrypt_caesar(ciphertext, key)
            # بنقيّم جودة النتيجة
            score = score_text(decrypted)

            # لو النتيجة دي أحسن من اللي عندنا نحدّث الأفضل
            if score > best_score:
                best_score = score
                best_key = key
                best_decryption = decrypted

    print(f"\n=== Best Key Found: {best_key} | Score: {best_score} matched trigrams ===")
    # بنرجع أفضل نص مفكوك
    return best_decryption


# =================== Example Usage ===================
ciphertext = (
    "Qrz, zkhq brx uxq wklv frgh, lw zloo shuirup iuhtxhqfb dqdobvlv rq wkh surylghg "
    "flskhuwhaw. Lw zloo dvvxph wkdw wkh prvw frpprq ohwwhu lq wkh flskhuwhaw uhsuhvhqwv "
    "'h' dqg fdofxodwh wkh nhb dffruglqjob. Wkh flskhuwhaw zloo eh ghfubswhg xvlqj wkh "
    "nhb, dqg zklwh vsdfhv zloo eh pdlqwdlqhg"
)

plaintext = trigram_frequency_analysis(ciphertext)
print("\nDecrypted Text:")
print(plaintext)