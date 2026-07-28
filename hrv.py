from csv import reader
from fileinput import filename
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import math
from pathlib import Path
import os


from sklearn import metrics

class Reader:
    """Class to read and process HRV data from a CSV file
    for calculating HRV metrics.
    """
    def __init__(self, file_in):
        
        try:
            self.filein = file_in
            self.df = pd.read_csv(file_in)
            self.df.dropna(inplace=True) #Eleminate rows with missing values
            self.formatted_df = self.df.copy()
            self.filename = os.path.basename(file_in)
                
            self.time_next()
            self.type_next()
            self.rr()
            self.rr_type()
            self.rr_next()
            self.diff()
            self.diff_squared()
            self.rr_next_type()
        
        # Handle exceptions for file reading and processing
        except FileNotFoundError:
            print(f'Error: File {file_in} not found.')
        except pd.errors.EmptyDataError:
            print(f'Error: File {file_in} is empty.')
        except pd.errors.ParserError:
            print(f'Error: File {file_in} is not a valid CSV file.')
          
        
    def time_next(self):
        self.df['time_next'] = self.df['time'].shift(-1)
        
    def type_next(self):
        self.df['type_next'] = self.df['type'].shift(-1)
        
    def rr(self):
            self.df['rr'] = self.df['time_next'] - self.df['time']
        
    def rr_type(self):
            self.df['rr_type'] = self.df['type'] + '-' + self.df['type_next']
        
    def rr_next(self):
            self.df['rr_next'] = self.df['rr'].shift(-1)
        
    def diff(self):
            self.df['diff'] = abs(self.df['rr'] - self.df['rr_next'])
        
    def diff_squared(self):
            self.df['diff_squared'] = self.df['diff'] ** 2
        
    def rr_next_type(self):
            self.df['rr_type_next'] = self.df['rr_type'].shift(-1)
        
        
        
class calculate_HRV_metrics(Reader):
    """
    Class to calculate HRV metrics from HRV data.
    Inherits from the Reader class to access the processed HRV data.
        The class calculates the following HRV metrics:
        - n: The number of N-N intervals
        - mean_n_n: The mean of N-N intervals
        - mean_bpm: The mean heart rate in beats per minute
        - sdnn_ms: The standard deviation of N-N intervals in milliseconds
        - rmssd: The root mean square of successive differences between N-N intervals
        - pnn20: The percentage of successive N-N intervals that differ by more than 20 ms
        - pnn50: The percentage of successive N-N intervals that differ by more than 50 ms
    """

    
    minimum_valid_data = 500 #Minimum number of N-N intervals required for valid HRV analysis
    
    def __init__(self, file_in, filename):
        super().__init__(file_in)
        self.filename = filename
        self.file_in = file_in
        
        self.df_all = self.df.copy()
        self.df_nn = self.df_all[self.df_all['rr_type'] == 'N-N']
    
        
    def check_validity(self):
        """Check if the HRV data is valid based on the minimum number of N-N intervals.

        Returns:
            bool: True if the number of N-N intervals is greater than or equal to the minimum required, False otherwise.
        """
        return self.n() >= self.minimum_valid_data     
        
    def __str__(self):
        return f"HRV Metrics for {self.filename}: mean_n_n={self.mean_n_n()}, mean_bpm={self.mean_bpm():.1f}, sdnn_ms={self.sdnn_ms():.1f} ms, rmssd={self.rmssd():.1f} ms, pnn20={self.pnn20():.1f}%, pnn50={self.pnn50():.1f}%"    
    
    def n(self):
        return int(len(self.df_nn))
 
    def mean_n_n(self):
        mean_n_n = int(self.df_nn['rr'].mean())
        return mean_n_n
 
    def mean_bpm(self):
        mean_bpm = (1000 / self.mean_n_n()) * 60
        return mean_bpm
 
    def sdnn_ms(self):
        sdnn_ms = self.df_nn['rr'].std()
        return sdnn_ms
 
    def rmssd(self):
        sequential_ntype = self.df_all[
        (self.df_all['rr_type'] == 'N-N') &
        (self.df_all['rr_type_next'] == 'N-N')
    ]
        rmssd = math.sqrt(sequential_ntype['diff_squared'].mean())
        return rmssd
 
    def pnn20(self):
        sequential_ntype = self.df_all[
            (self.df_all['rr_type'] == 'N-N') &
            (self.df_all['rr_type_next'] == 'N-N')
        ]
        filtered_diff = sequential_ntype['diff'].abs() > 20
        pnn20 = filtered_diff.sum() / len(sequential_ntype) * 100
        return pnn20
 
    def pnn50(self):
        sequential_ntype = self.df_all[
            (self.df_all['rr_type'] == 'N-N') &
            (self.df_all['rr_type_next'] == 'N-N')
        ]
        filter_diff = sequential_ntype['diff'].abs() > 50
        pnn50 = filter_diff.sum() / len(sequential_ntype) * 100
        return pnn50
 
    def result(self):
        
        if not self.check_validity():
            
            return {
                'filename': self.filename,
                'n': int(self.n()),
                'mean nn': None,
                'mean bpm': None,
                'sdnn': None,
                'rmssd': None,
                'pnn20': None,
                'pnn50': None
            }
        else:    
            results = {
                'filename': self.filename,
                'n': int(self.n()),
                'mean nn': int(self.mean_n_n()),
                'mean bpm': round(float(self.mean_bpm()), 1),
                'sdnn': round(float(self.sdnn_ms()), 1),
                'rmssd': round(float(self.rmssd()), 1),
                'pnn20': round(float(self.pnn20()), 1),
                'pnn50': round(float(self.pnn50()), 1)
            }
            return results

def process_HRV_files(file_in, file_out):
    """
    Process HRV files and save the results to a CSV file.
    Handle exceptions gracefully and continue processing other
    files if file does not exist or if there is an error in processing a file.
    
    """
    results = []
    
    for file in os.listdir(file_in):
        if not file.endswith('.csv'):
            continue
        #If the named file does not exist, skip it and continue to the next file
        try:
            file_path = os.path.join(file_in, file)
            hrv_matrics = calculate_HRV_metrics(file_path, file)
            results.append(hrv_matrics.result())
        except Exception as error:
            print(f'Error: {error} in file: {file}')
            continue
        
    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(by='filename')
    results_df.to_csv(os.path.join(file_out, 'fantasia.csv'), index=False)
    
    
    
    
#Use by entering the investing_hrv_dataset FOLDER paths for the input and output path to save in CSV file_out. 
process_HRV_files('/Users/zyao/Desktop/Data Science CW2/Upload-Coursework2-2/investigating_hrv_dataset', '/Users/zyao/Desktop/Data Science CW2/Upload-Coursework2-2/File_out')          
