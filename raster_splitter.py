import os
import math
import rasterio
from rasterio.windows import Window


def split_large_raster(
    input_file,
    output_folder,
    preferred_tile_size=2048,
    min_tile_size=1024
):
    
    os.makedirs(output_folder, exist_ok=True)

    with rasterio.open(input_file) as src:

        width = src.width
        height = src.height

        profile = src.profile.copy()

        cols = max(1, math.ceil(width / preferred_tile_size))
        rows = max(1, math.ceil(height / preferred_tile_size))

        while cols > 1 and (width / cols) < min_tile_size:
            cols -= 1

        while rows > 1 and (height / rows) < min_tile_size:
            rows -= 1

        tile_width = math.ceil(width / cols)
        tile_height = math.ceil(height / rows)

        print(f"image size : {width} x {height}")
        print(f"grid : {rows} x {cols}")
        print(f"piece size : {tile_width} x {tile_height}")

        tile_id = 1

        for row in range(rows):
            for col in range(cols):

                left = col * tile_width
                top = row * tile_height

                right = min(left + tile_width, width)
                bottom = min(top + tile_height, height)

                window = Window(
                    left,
                    top,
                    right - left,
                    bottom - top
                )

                transform = src.window_transform(window)

                out_profile = profile.copy()
                out_profile.update(
                    width=int(window.width),
                    height=int(window.height),
                    transform=transform
                )

                output_path = os.path.join(
                    output_folder,
                    f"tile_{tile_id:04d}.tif"
                )

                with rasterio.open(output_path, "w", **out_profile) as dst:
                    dst.write(src.read(window=window))

                tile_id += 1

    print(f"\nTotal {tile_id-1} pieces created.") 

split_large_raster(
    input_file= r"input_file_path",
    output_folder= r"output_folder_path"
)
