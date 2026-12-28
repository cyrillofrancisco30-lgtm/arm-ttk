# XA-TRUST: confira a prova voce mesmo

Voce nao precisa confiar em ninguem. Rode os comandos abaixo e o seu
computador diz se a prova e verdadeira ou se foi alterada.

## O que foi provado

- Uma execucao automatica no GitHub gerou dois arquivos de evidencia.
- Eles foram assinados com uma chave secreta que so existe dentro do
  GitHub Actions. Ela nunca foi publicada.
- A chave publica, que so serve para conferir, esta em keys/ci_ed25519.pub
- Se alguem alterar uma unica letra dos arquivos, a conferencia falha.

## O que NAO foi provado

- Isto nao e autorizacao do Banco Central, da CVM ou de nenhum orgao.
- A assinatura prova que os arquivos nao foram alterados depois de
  assinados. Nao prova, sozinha, aprovacao do sistema para qualquer uso.

## Como conferir

Precisa de Python 3 e Git. Nao precisa de conta no GitHub.
Se a pasta arm-ttk ja existir, nao clone de novo: entre nela.

    git clone https://github.com/cyrillofrancisco30-lgtm/arm-ttk
    cd arm-ttk
    curl -L -o xa-evidence.zip https://github.com/cyrillofrancisco30-lgtm/arm-ttk/releases/download/evidence-v1/xa-evidence.zip
    python3 -c "import zipfile; zipfile.ZipFile('xa-evidence.zip').extractall('.')"
    pip install cryptography
    python3 verify.py

## Como ler o resultado

- VALIDA nos dois arquivos: prova autentica, nao foi alterada.
- REJEITADA em qualquer um: foi alterada ou nao veio da chave daqui.

Teste voce mesmo: mude uma letra em
xa-evidence/evidence/evidence/manifest.json e rode de novo.
Vai dar REJEITADA. Desfaca e volta a dar VALIDA.
