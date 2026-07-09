from dataclasses import dataclass
import geopandas as gpd
import pandas as pd


@dataclass
class RoadNetworkAgent:
    default_lane_width_m: float = 3.5

    def classify_road(self, highway_value: str) -> str:
        if highway_value in {"motorway", "trunk", "primary"}:
            return "major_access"
        if highway_value in {"secondary", "tertiary"}:
            return "local_connector"
        return "service_or_internal"

    def add_mesh_fields(self, edges: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
        edges = edges.copy()
        edges["road_class"] = edges["highway"].astype(str).map(self.classify_road)
        lanes = edges["lanes"] if "lanes" in edges.columns else pd.Series(2, index=edges.index)
        edges["lane_count_est"] = lanes.fillna(2).astype(str).str.extract(r"(\d+)").fillna(2).astype(int)
        edges["mesh_width_m"] = edges["lane_count_est"] * self.default_lane_width_m
        return edges
