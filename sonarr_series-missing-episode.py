#!/usr/bin/python

"""Report Sonarr seasons that are missing episode files."""

import json
import os

import requests


class MissingEpisodes:
    """Find series seasons in Sonarr that are not fully downloaded."""

    sonarr_api_key = os.environ.get("SONARR_KEY")
    sonar_endpoint = "127.0.0.1:8989"
    jackett_api_key = os.environ.get("JACKETT_KEY")
    all_series = None

    def search_missing(self, show, season):
        """Print the season number and non-secret episode statistics."""
        statistics = season["statistics"]
        print(f"{show['title']} - {season['seasonNumber']}")
        print(
            "episodeFileCount="
            + str(statistics["episodeFileCount"])
            + " episodeCount="
            + str(statistics["episodeCount"])
            + " totalEpisodeCount="
            + str(statistics["totalEpisodeCount"])
            + " percentOfEpisodes="
            + str(statistics["percentOfEpisodes"])
        )
        # curl -k -i --verbose -H "Accept: application/json" -H "Content-Type:application/json" "http://192.168.0.30:9117/api/v2.0/indexers/all/results/torznab?t=tvsearch&q=blacklist&season=6&apikey=qfrjm4sva4iriur4labcjdthcq2x0ge1"

    def find_missing(self):
        """Fetch series from Sonarr and report incomplete seasons."""
        series_json_endpoint = "http://" + self.sonar_endpoint + "/api/series"
        result = requests.get(
            series_json_endpoint,
            headers={"X-Api-Key": self.sonarr_api_key},
            timeout=30,
        )
        self.all_series = json.loads(result.text)

        for show in self.all_series:
            for season in show["seasons"]:
                season_number = season["seasonNumber"]
                percent_complete = season["statistics"]["percentOfEpisodes"]
                if season_number != 0 and percent_complete != 100.0:
                    self.search_missing(show, season)


if __name__ == "__main__":
    missing_episodes = MissingEpisodes()
    missing_episodes.find_missing()
