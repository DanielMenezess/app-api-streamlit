import streamlit as st
import requests
def buscar_pokemon(nome):
    url = f"https://pokeapi.co/api/v2/pokemon/{nome.lower().strip()}"
    resposta = requests.get(url)
    if resposta.status_code != 200:
        return None
    return resposta.json()
def formatar_pokemon(dados):
    tipos = {
        "normal": "Normal",
        "fire": "Fogo",
        "water": "Água",
        "electric": "Elétrico",
        "grass": "Grama",
        "ice": "Gelo",
        "fighting": "Lutador",
        "poison": "Veneno",
        "ground": "Terrestre",
        "flying": "Voador",
        "psychic": "Psíquico",
        "bug": "Inseto",
        "rock": "Pedra",
        "ghost": "Fantasma",
        "dragon": "Dragão",
        "dark": "Sombrio",
        "steel": "Aço",
        "fairy": "Fada"
    }
    nome = dados["name"].capitalize()
    numero = dados["id"]
    altura = dados["height"] / 10
    peso = dados["weight"] / 10
    imagem = dados["sprites"]["front_default"]
    tipos_pokemon = [
        tipos[tipo["type"]["name"]]
        for tipo in dados["types"]
    ]
    habilidades = [
        habilidade["ability"]["name"].capitalize()
        for habilidade in dados["abilities"]
    ]
    return {
    "nome": nome,
    "numero": numero,
    "altura": altura,
    "peso": peso,
    "imagem": imagem,
    "tipos": ", ".join(tipos_pokemon),
    "habilidades": ", ".join(habilidades)
}
st.set_page_config(
    page_title="PokéBusca",
    page_icon="⚡",
    layout="centered"
)
st.title("⚡ PokéBusca")
st.write("Pesquise informações sobre um Pokémon!")
nome = st.text_input(
    "Digite o nome do Pokémon:",
    placeholder="Exemplo: pikachu"
)
if st.button("🔎 Buscar Pokémon"):
    if nome.strip() == "":
        st.warning("Digite o nome de um Pokémon.")
    else:
        dados = buscar_pokemon(nome)
        if dados is None:
            st.error(
                "❌ Pokémon não encontrado. "
                "Verifique o nome e tente novamente."
            )
        else:
            pokemon = formatar_pokemon(dados)
            st.header(f"{pokemon['nome']} #{pokemon['numero']}")
            st.divider()
            coluna1, coluna2 = st.columns(2)
            with coluna1:
                st.image(
                    pokemon["imagem"],
                    width=200
                )
            with coluna2:
                st.metric(
                    "Tipo",
                    pokemon["tipos"]
                )
                st.metric(
                    "Altura",
                    f"{pokemon['altura']} m"
                )
                st.metric(
                    "Peso",
                    f"{pokemon['peso']} kg"
                )
                st.write(f"**Habilidades:** {pokemon['habilidades']}")