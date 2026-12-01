import requests

def main():
    try:
        response = requests.get(
            "https://v2.jokeapi.dev/joke/Any",
            params={"lang": "fr", "safe-mode": ""},
            timeout=10,
        )
        response.raise_for_status()
        joke = response.json()
    except (requests.RequestException, ValueError) as error:
        print(f"Impossible de récupérer une blague : {error}")
        return 1

    if joke.get("error"):
        print("Aucune blague n’a été renvoyée par l’API.")
        return 1

    if joke["type"] == "single":
        print(joke["joke"])
    else:
        print(joke["setup"])
        print(joke["delivery"])

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
