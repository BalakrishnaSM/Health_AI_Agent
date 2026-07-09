import json
import os


class PortfolioAnalyzer:

    def __init__(self, folder):

        self.folder = folder

        self.projects = []

        self.load_projects()

    def load_projects(self):

        for file in os.listdir(self.folder):

            if file.endswith(".json"):

                with open(
                    os.path.join(self.folder,file),
                    encoding="utf8"
                ) as f:

                    self.projects.append(
                        json.load(f)
                    )

    def portfolio_metrics(self):

        total=len(self.projects)

        green=0
        amber=0
        red=0

        completion=[]

        risks=[]

        for p in self.projects:

            rag=p["health"]["rag"]

            if rag=="GREEN":
                green+=1

            elif rag=="AMBER":
                amber+=1

            else:
                red+=1

            completion.append(
                p["metrics"]["completion"]
            )

            risks.extend(
                p["health"]["reasons"]
            )

        return {

            "projects":total,

            "green":green,

            "amber":amber,

            "red":red,

            "avg_completion":
                sum(completion)/len(completion),

            "top_risks":risks
        }
    
    
