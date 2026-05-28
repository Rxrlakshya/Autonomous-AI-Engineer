import requests
from bs4 import BeautifulSoup


def get_github_trends():

    url = "https://github.com/trending"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    repos = soup.find_all("article")

    trends = []

    for repo in repos[:10]:

        title = repo.h2.text.strip()

        title = title.replace("\n", "")
        title = title.replace(" ", "")

        trends.append(title)

    return trends


if __name__ == "__main__":

    print("\nTrending GitHub Repositories:\n")

    data = get_github_trends()

    for index, repo in enumerate(data, start=1):

        print(f"{index}. {repo}")