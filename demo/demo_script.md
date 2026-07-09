# 3-Minute Demo Script

## 0:00 - 0:30 Opening

This project is called AirportTwin AI. It is an AI-agent-driven prototype for generating a simulation-ready digital twin of Hong Kong International Airport perimeter roads and the North Lantau airport access area.

The goal is not to create a beautiful manual 3D model. The goal is to show a repeatable engineering pipeline from public spatial data to digital twin assets and smart mobility scenarios.

## 0:30 - 1:10 GIS Pipeline

The pipeline starts with OpenStreetMap data. The Spatial Data Agent downloads the drivable road network around HKIA using OSMnx. The data is projected into Hong Kong 1980 Grid so road length and width calculations are in meters.

The Road Network Agent then classifies roads, preserves bridge and tunnel attributes, estimates lane placeholders, and prepares route candidates for shuttles, taxis, cargo vehicles, and emergency vehicles.

## 1:10 - 1:50 Scene And Asset Pipeline

The Scene Builder Agent uses Blender Python to generate a simplified 3D environment. It creates semantic collections for roads, airport blocks, street furniture, traffic signals, vegetation, and scenario objects.

The Asset Management Agent organizes these outputs into a USD-ready structure. Each asset class has metadata fields so the scene remains traceable and simulation-oriented.

## 1:50 - 2:30 Scenarios

The prototype includes three smart mobility scenarios: autonomous staff shuttle during weekday morning peak, cargo congestion near logistics access roads, and heavy rain with emergency vehicle priority routing.

Each scenario defines traffic density, vehicle types, pedestrian density, weather, visibility, priority routes, and expected simulation metrics.

## 2:30 - 3:00 Closing

The main value of AirportTwin AI is pipeline thinking. I may not be a traditional 3D artist, but I can design an AI-assisted digital twin workflow that turns real-world spatial data into structured, simulation-ready smart mobility environments.

With official airport GIS and traffic data, this could be extended toward Omniverse, SUMO, CARLA, or other simulation platforms.

