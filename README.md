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
`pip install -r requirements.txt`

## Usage
You can run the script by importing the `split_large_raster` function into your own Python code:

```python
from raster_splitter import split_large_raster

split_large_raster(
    input_file="path/to/large_raster.tif",
    output_folder="path/to/output_tiles",
    preferred_tile_size=2048,
    min_tile_size=1024
)
```
## Author
**Nil Işıl**

