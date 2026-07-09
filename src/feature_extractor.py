import pandas as pd
import re


class FeatureExtractor:

    def __init__(self, workbook):
        self.workbook = workbook
        self.project_df = workbook["Outokumpu- S2P Project"]
        self.summary_df = workbook["Summary"]
        self.comments_df = workbook["Comments"]

    def extract(self):

        return {

            "project_name": self.project_name(),

            "completion": self.project_completion(),

            "status_counts": self.status_counts(),

            "critical_tasks": self.critical_tasks(),

            "critical_delayed": self.critical_delayed(),

            "high_variance": self.high_variance(),

            "avg_variance": self.average_variance(),

            "on_hold": self.on_hold(),

            "at_risk": self.at_risk(),

            "rag_distribution": self.rag_distribution(),

            "latest_comments": self.latest_comments(),

            "schedule_health": self.schedule_health(),

            "priority_distribution": self.priority_distribution()

        }
    
    def parse_variance(self):

        variance = (
            self.project_df["Variance"]
            .astype(str)
            .str.replace("d", "", regex=False)
            .str.replace("D", "", regex=False)
            .str.strip()
        )

        return pd.to_numeric(
            variance,
            errors="coerce"
        ).fillna(0)

    def project_name(self):
        return "Outokumpu- S2P Project"

    def project_completion(self):

        row = self.summary_df[
            self.summary_df["Project Name"]=="% Complete"
        ]

        if len(row):

            return float(row.iloc[0,1])*100

        return None

    def status_counts(self):

        return self.project_df["Status"].value_counts(dropna=False).to_dict()

    def critical_tasks(self):

        return self.project_df["Critical ?"].fillna(0).astype(int).sum()

    def critical_delayed(self):

        critical = self.project_df["Critical ?"].fillna(0).astype(int) == 1

        variance = self.parse_variance()

        delayed = variance > 0

        return (critical & delayed).sum()

    def average_variance(self):
        variance = self.parse_variance()

        return variance.mean()

    def on_hold(self):

        row = self.summary_df[
            self.summary_df["Project Name"] == "On Hold"
        ]

        if len(row):
            return int(row.iloc[0,1])

        return 0


    def high_variance(self):

        variance = pd.to_numeric(
            self.project_df["Variance"],
            errors="coerce"
        ).fillna(0)

        return (variance > 10).sum()
    

    def on_hold(self):

        row = self.summary_df[
            self.summary_df["Project Name"] == "On Hold"
        ]

        if len(row):
            return int(row.iloc[0,1])

        return 0


    def at_risk(self):

        row = self.summary_df[
            self.summary_df["Project Name"] == "At Risk"
        ]

        if len(row):
            return row.iloc[0,1]

        return "Unknown"

    def schedule_health(self):

        row = self.summary_df[
            self.summary_df["Project Name"] == "Schedule Health"
        ]

        if len(row):
            return row.iloc[0,1]

        return "Unknown"
    def project_status(self):

        row = self.summary_df[
            self.summary_df["Project Name"] == "Project Status"
        ]

        if len(row):
            return row.iloc[0,1]

        return "Unknown"

    def rag_distribution(self):

        return self.project_df["RAG"].value_counts().to_dict()


    def priority_distribution(self):

        return self.project_df["Priority"].value_counts().to_dict()

    def latest_comments(self):

        comments=[]

        df=self.comments_df

        for index,row in df.iterrows():

            text=row.iloc[1]

            if pd.notna(text):

                comments.append(str(text))

        return comments[-5:]