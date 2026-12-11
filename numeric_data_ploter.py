import matplotlib.pyplot as plt
import numpy as np

# def get_bag_data(topics: list[str], bag_path: str ) -> np.ndarray:
#     # @brief reads data topics from a given bag and returns the parsed series
#     # @param topics the data topics to be returned
#     # @bag_path path to the bag from which you want to extract the data

#     reader = SequentialReader()
#     reader.open(
#         StorageOptions(uri=bag_path, storage_i: ""),
#         ConverterOptions("cdr","cdr"),
#     )

#     records = []
#     while reader.has_next():
#         records.append()

#     return

def plot_data( series: list[list[list,list]], xlabel: str = "", ylabel: str = "", miny = 0, maxy = 0):
    # @brief plots received data on time
    # @param xseries
    # @param yseries
    if not miny: 
        ymin = min(series[0])
    else:
        ymin = miny
    
    if not minx: 
        xmin = min(series[1]) 
    else: 
        xmin = minx

    for yserie, xserie in series:
        plt.plot(yserie, xserie)
        plt.axis([0, 8, ymin, 10])
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)

    plt.savefig("figure.png")



