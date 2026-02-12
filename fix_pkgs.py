import json
import re

input_file = "pkgs.json"
output_file = "pkgs_fixed.json"

with open(input_file, "r", encoding="utf-8") as f:
    raw = f.read()

# 1️⃣ Corrigir abertura inválida "{ {"
raw = re.sub(r'^\s*\{\s*\{', '{', raw, count=1)

# 2️⃣ Remover vírgulas antes de ] ou }
raw = re.sub(r",\s*([\]}])", r"\1", raw)

# 3️⃣ Se começar com { mas não tiver "packages", encapsular
raw_stripped = raw.strip()

if raw_stripped.startswith("{") and '"packages"' not in raw_stripped:
    # remover primeira e última chave se necessário
    if raw_stripped.startswith("{") and raw_stripped.endswith("}"):
        raw_stripped = raw_stripped[1:-1].strip()

    raw_stripped = '{\n  "packages": [\n' + raw_stripped + '\n  ]\n}'

# 4️⃣ Validar JSON
try:
    data = json.loads(raw_stripped)
except json.JSONDecodeError as e:
    print("❌ Erro no JSON:", e)
    exit()

# 5️⃣ Guardar ficheiro corrigido
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("✅ Ficheiro corrigido com sucesso!")
print("📁 Criado:", output_file)
