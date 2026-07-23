# Raster Splitter

A simple and efficient Python script to split large spatial raster files (`.tif`) into smaller, manageable tiles. It calculates the optimal grid size based on user-defined tile dimensions while maintaining the original geospatial metadata and coordinate reference system (CRS).

## Features
- Splits large GeoTIFF files into smaller tiles without losing spatial referencing.
- Automatically calculates the optimal number of rows and columns based on preferred and minimum tile sizes.
- Preserves the original raster profile (transform, CRS, data type).

## Prerequisites
- Python 3.x
- `rasterio`

Install the required dependencies using:
```bash
pip install -r requirements.txt

## Author
**Nil Işıl**
