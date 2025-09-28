2025-09-24 23:32:25,649 - Data_preprocessing.py - DEBUG - Ingested data loaded from: {path}
2025-09-24 23:32:25,649 - Data_preprocessing.py - DEBUG - Total missing values in the DataFrame: 
longitude               0
latitude                0
housing_median_age      0
total_rooms             0
total_bedrooms        207
population              0
households              0
median_income           0
median_house_value      0
ocean_proximity         0
dtype: int64
2025-09-24 23:32:25,664 - Data_preprocessing.py - DEBUG - Values counts for ocean_proximity:
ocean_proximity
<1H OCEAN     9136
INLAND        6551
NEAR OCEAN    2658
NEAR BAY      2290
ISLAND           5
Name: count, dtype: int64
2025-09-24 23:32:25,678 - Data_preprocessing.py - DEBUG - Missing values in total_bedrooms filled with total median: 435.0
2025-09-24 23:32:25,711 - Data_preprocessing.py - DEBUG - Duplicates rows dropped successfully
2025-09-24 23:32:25,721 - Data_preprocessing.py - DEBUG - Applied one-hot encoding on ocean_proximity
2025-09-24 23:32:25,746 - Data_preprocessing.py - DEBUG - X in Dataframe:        housing_median_age  total_bedrooms  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN
0                    41.0           129.0  ...                      True                       False
1                    21.0          1106.0  ...                      True                       False
2                    52.0           190.0  ...                      True                       False
3                    52.0           235.0  ...                      True                       False
4                    52.0           280.0  ...                      True                       False
...                   ...             ...  ...                       ...                         ...
20635                25.0           374.0  ...                     False                       False
20636                18.0           150.0  ...                     False                       False
20637                17.0           485.0  ...                     False                       False
20638                18.0           409.0  ...                     False                       False
20639                16.0           616.0  ...                     False                       False

[20640 rows x 8 columns]
2025-09-24 23:32:25,751 - Data_preprocessing.py - DEBUG - y in Dataframe: 0        452600.0
1        358500.0
2        352100.0
3        341300.0
4        342200.0
           ...   
20635     78100.0
20636     77100.0
20637     92300.0
20638     84700.0
20639     89400.0
Name: median_house_value, Length: 20640, dtype: float64
2025-09-24 23:32:25,753 - Data_preprocessing.py - DEBUG - Performed train_test split
2025-09-24 23:32:25,771 - Data_preprocessing.py - DEBUG - Preprocessing complete
2025-09-24 23:32:25,776 - Data_preprocessing.py - ERROR - Preprocessing pipeline failed: not enough values to unpack (expected 5, got 4)
2025-09-24 23:34:19,709 - Data_preprocessing.py - DEBUG - Ingested data loaded from: {path}
2025-09-24 23:34:19,716 - Data_preprocessing.py - DEBUG - Total missing values in the DataFrame: 
longitude               0
latitude                0
housing_median_age      0
total_rooms             0
total_bedrooms        207
population              0
households              0
median_income           0
median_house_value      0
ocean_proximity         0
dtype: int64
2025-09-24 23:34:19,719 - Data_preprocessing.py - DEBUG - Values counts for ocean_proximity:
ocean_proximity
<1H OCEAN     9136
INLAND        6551
NEAR OCEAN    2658
NEAR BAY      2290
ISLAND           5
Name: count, dtype: int64
2025-09-24 23:34:19,725 - Data_preprocessing.py - DEBUG - Missing values in total_bedrooms filled with total median: 435.0
2025-09-24 23:34:19,748 - Data_preprocessing.py - DEBUG - Duplicates rows dropped successfully
2025-09-24 23:34:19,753 - Data_preprocessing.py - DEBUG - Applied one-hot encoding on ocean_proximity
2025-09-24 23:34:19,773 - Data_preprocessing.py - DEBUG - X in Dataframe:        housing_median_age  total_bedrooms  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN
0                    41.0           129.0  ...                      True                       False
1                    21.0          1106.0  ...                      True                       False
2                    52.0           190.0  ...                      True                       False
3                    52.0           235.0  ...                      True                       False
4                    52.0           280.0  ...                      True                       False
...                   ...             ...  ...                       ...                         ...
20635                25.0           374.0  ...                     False                       False
20636                18.0           150.0  ...                     False                       False
20637                17.0           485.0  ...                     False                       False
20638                18.0           409.0  ...                     False                       False
20639                16.0           616.0  ...                     False                       False

[20640 rows x 8 columns]
2025-09-24 23:34:19,776 - Data_preprocessing.py - DEBUG - y in Dataframe: 0        452600.0
1        358500.0
2        352100.0
3        341300.0
4        342200.0
           ...   
20635     78100.0
20636     77100.0
20637     92300.0
20638     84700.0
20639     89400.0
Name: median_house_value, Length: 20640, dtype: float64
2025-09-24 23:34:19,785 - Data_preprocessing.py - DEBUG - Performed train_test split
2025-09-24 23:34:19,800 - Data_preprocessing.py - DEBUG - Preprocessing complete
2025-09-24 23:34:19,816 - Data_preprocessing.py - DEBUG - Training DataFrame Build Successfully:        housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0                0.348490        0.211228    0.768276  ...                 -0.355646                    2.629758  103000.0
1                1.618118        0.593094   -0.098901  ...                 -0.355646                    2.629758  382100.0
2               -1.952710       -0.495226   -0.449818  ...                 -0.355646                    2.629758  172600.0
3                0.586545       -0.409306   -0.007434  ...                 -0.355646                    2.629758   93400.0
4                1.142008       -0.256559   -0.485877  ...                 -0.355646                   -0.380263   96500.0
...                   ...             ...         ...  ...                       ...                         ...       ...
16507            0.507194       -0.805492   -0.675847  ...                 -0.355646                   -0.380263  229200.0
16508            0.348490        0.075188    0.287195  ...                 -0.355646                   -0.380263   97800.0
16509            0.586545        0.072801    0.289833  ...                 -0.355646                   -0.380263  222100.0
16510           -1.079841        0.139628    0.308303  ...                 -0.355646                   -0.380263  283500.0
16511            1.856173        1.853254    1.048834  ...                  2.811787                   -0.380263  325000.0

[16512 rows x 9 columns]
2025-09-24 23:34:19,839 - Data_preprocessing.py - DEBUG - Testing DataFrame Build Successfully:       housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0              -0.286324       -0.247012   -0.030301  ...                 -0.355646                   -0.380263   47700.0
1               0.110435       -0.247012    0.121851  ...                 -0.355646                   -0.380263   45800.0
2               1.856173       -0.247012   -0.102419  ...                  2.811787                   -0.380263  500001.0
3              -0.921138       -0.247012    0.244979  ...                 -0.355646                   -0.380263  218600.0
4               0.427842       -0.247012   -0.319653  ...                 -0.355646                    2.629758  278000.0
...                  ...             ...         ...  ...                       ...                         ...       ...
4123           -1.000489       -0.134839   -0.066360  ...                 -0.355646                   -0.380263  263300.0
4124           -0.048268        0.829374    0.196607  ...                 -0.355646                    2.629758  266800.0
4125           -0.286324       -0.001186    0.139441  ...                 -0.355646                   -0.380263  500001.0
4126            0.586545       -0.173026   -0.175417  ...                 -0.355646                   -0.380263   72300.0
4127           -0.921138       -0.180186    0.215077  ...                 -0.355646                   -0.380263  151500.0

[4128 rows x 9 columns]
2025-09-24 23:34:19,844 - Data_preprocessing.py - ERROR - Error while saving preprocessed data :Cannot save file into a non-existent directory: 'Artifacts\Preprocesses'
2025-09-24 23:34:19,845 - Data_preprocessing.py - ERROR - Preprocessing pipeline failed: Cannot save file into a non-existent directory: 'Artifacts\Preprocesses'
2025-09-24 23:38:05,210 - Data_preprocessing.py - DEBUG - Ingested data loaded from: {path}
2025-09-24 23:38:05,215 - Data_preprocessing.py - DEBUG - Total missing values in the DataFrame: 
longitude               0
latitude                0
housing_median_age      0
total_rooms             0
total_bedrooms        207
population              0
households              0
median_income           0
median_house_value      0
ocean_proximity         0
dtype: int64
2025-09-24 23:38:05,220 - Data_preprocessing.py - DEBUG - Values counts for ocean_proximity:
ocean_proximity
<1H OCEAN     9136
INLAND        6551
NEAR OCEAN    2658
NEAR BAY      2290
ISLAND           5
Name: count, dtype: int64
2025-09-24 23:38:05,233 - Data_preprocessing.py - DEBUG - Missing values in total_bedrooms filled with total median: 435.0
2025-09-24 23:38:05,249 - Data_preprocessing.py - DEBUG - Duplicates rows dropped successfully
2025-09-24 23:38:05,256 - Data_preprocessing.py - DEBUG - Applied one-hot encoding on ocean_proximity
2025-09-24 23:38:05,274 - Data_preprocessing.py - DEBUG - X in Dataframe:        housing_median_age  total_bedrooms  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN
0                    41.0           129.0  ...                      True                       False
1                    21.0          1106.0  ...                      True                       False
2                    52.0           190.0  ...                      True                       False
3                    52.0           235.0  ...                      True                       False
4                    52.0           280.0  ...                      True                       False
...                   ...             ...  ...                       ...                         ...
20635                25.0           374.0  ...                     False                       False
20636                18.0           150.0  ...                     False                       False
20637                17.0           485.0  ...                     False                       False
20638                18.0           409.0  ...                     False                       False
20639                16.0           616.0  ...                     False                       False

[20640 rows x 8 columns]
2025-09-24 23:38:05,278 - Data_preprocessing.py - DEBUG - y in Dataframe: 0        452600.0
1        358500.0
2        352100.0
3        341300.0
4        342200.0
           ...   
20635     78100.0
20636     77100.0
20637     92300.0
20638     84700.0
20639     89400.0
Name: median_house_value, Length: 20640, dtype: float64
2025-09-24 23:38:05,289 - Data_preprocessing.py - DEBUG - Performed train_test split
2025-09-24 23:38:05,306 - Data_preprocessing.py - DEBUG - Preprocessing complete
2025-09-24 23:38:05,325 - Data_preprocessing.py - DEBUG - Training DataFrame Build Successfully:        housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0                0.348490        0.211228    0.768276  ...                 -0.355646                    2.629758  103000.0
1                1.618118        0.593094   -0.098901  ...                 -0.355646                    2.629758  382100.0
2               -1.952710       -0.495226   -0.449818  ...                 -0.355646                    2.629758  172600.0
3                0.586545       -0.409306   -0.007434  ...                 -0.355646                    2.629758   93400.0
4                1.142008       -0.256559   -0.485877  ...                 -0.355646                   -0.380263   96500.0
...                   ...             ...         ...  ...                       ...                         ...       ...
16507            0.507194       -0.805492   -0.675847  ...                 -0.355646                   -0.380263  229200.0
16508            0.348490        0.075188    0.287195  ...                 -0.355646                   -0.380263   97800.0
16509            0.586545        0.072801    0.289833  ...                 -0.355646                   -0.380263  222100.0
16510           -1.079841        0.139628    0.308303  ...                 -0.355646                   -0.380263  283500.0
16511            1.856173        1.853254    1.048834  ...                  2.811787                   -0.380263  325000.0

[16512 rows x 9 columns]
2025-09-24 23:38:05,346 - Data_preprocessing.py - DEBUG - Testing DataFrame Build Successfully:       housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0              -0.286324       -0.247012   -0.030301  ...                 -0.355646                   -0.380263   47700.0
1               0.110435       -0.247012    0.121851  ...                 -0.355646                   -0.380263   45800.0
2               1.856173       -0.247012   -0.102419  ...                  2.811787                   -0.380263  500001.0
3              -0.921138       -0.247012    0.244979  ...                 -0.355646                   -0.380263  218600.0
4               0.427842       -0.247012   -0.319653  ...                 -0.355646                    2.629758  278000.0
...                  ...             ...         ...  ...                       ...                         ...       ...
4123           -1.000489       -0.134839   -0.066360  ...                 -0.355646                   -0.380263  263300.0
4124           -0.048268        0.829374    0.196607  ...                 -0.355646                    2.629758  266800.0
4125           -0.286324       -0.001186    0.139441  ...                 -0.355646                   -0.380263  500001.0
4126            0.586545       -0.173026   -0.175417  ...                 -0.355646                   -0.380263   72300.0
4127           -0.921138       -0.180186    0.215077  ...                 -0.355646                   -0.380263  151500.0

[4128 rows x 9 columns]
2025-09-24 23:38:05,632 - Data_preprocessing.py - DEBUG - Preprocessed data saved at Artifacts/Preprocesses
2025-09-24 23:38:05,632 - Data_preprocessing.py - ERROR - Preprocessing pipeline failed: cannot access local variable 'e' where it is not associated with a value
2025-09-24 23:39:40,450 - Data_preprocessing.py - DEBUG - Ingested data loaded from: {path}
2025-09-24 23:39:40,450 - Data_preprocessing.py - DEBUG - Total missing values in the DataFrame: 
longitude               0
latitude                0
housing_median_age      0
total_rooms             0
total_bedrooms        207
population              0
households              0
median_income           0
median_house_value      0
ocean_proximity         0
dtype: int64
2025-09-24 23:39:40,455 - Data_preprocessing.py - DEBUG - Values counts for ocean_proximity:
ocean_proximity
<1H OCEAN     9136
INLAND        6551
NEAR OCEAN    2658
NEAR BAY      2290
ISLAND           5
Name: count, dtype: int64
2025-09-24 23:39:40,463 - Data_preprocessing.py - DEBUG - Missing values in total_bedrooms filled with total median: 435.0
2025-09-24 23:39:40,487 - Data_preprocessing.py - DEBUG - Duplicates rows dropped successfully
2025-09-24 23:39:40,494 - Data_preprocessing.py - DEBUG - Applied one-hot encoding on ocean_proximity
2025-09-24 23:39:40,509 - Data_preprocessing.py - DEBUG - X in Dataframe:        housing_median_age  total_bedrooms  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN
0                    41.0           129.0  ...                      True                       False
1                    21.0          1106.0  ...                      True                       False
2                    52.0           190.0  ...                      True                       False
3                    52.0           235.0  ...                      True                       False
4                    52.0           280.0  ...                      True                       False
...                   ...             ...  ...                       ...                         ...
20635                25.0           374.0  ...                     False                       False
20636                18.0           150.0  ...                     False                       False
20637                17.0           485.0  ...                     False                       False
20638                18.0           409.0  ...                     False                       False
20639                16.0           616.0  ...                     False                       False

[20640 rows x 8 columns]
2025-09-24 23:39:40,516 - Data_preprocessing.py - DEBUG - y in Dataframe: 0        452600.0
1        358500.0
2        352100.0
3        341300.0
4        342200.0
           ...   
20635     78100.0
20636     77100.0
20637     92300.0
20638     84700.0
20639     89400.0
Name: median_house_value, Length: 20640, dtype: float64
2025-09-24 23:39:40,524 - Data_preprocessing.py - DEBUG - Performed train_test split
2025-09-24 23:39:40,541 - Data_preprocessing.py - DEBUG - Preprocessing complete
2025-09-24 23:39:40,557 - Data_preprocessing.py - DEBUG - Training DataFrame Build Successfully:        housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0                0.348490        0.211228    0.768276  ...                 -0.355646                    2.629758  103000.0
1                1.618118        0.593094   -0.098901  ...                 -0.355646                    2.629758  382100.0
2               -1.952710       -0.495226   -0.449818  ...                 -0.355646                    2.629758  172600.0
3                0.586545       -0.409306   -0.007434  ...                 -0.355646                    2.629758   93400.0
4                1.142008       -0.256559   -0.485877  ...                 -0.355646                   -0.380263   96500.0
...                   ...             ...         ...  ...                       ...                         ...       ...
16507            0.507194       -0.805492   -0.675847  ...                 -0.355646                   -0.380263  229200.0
16508            0.348490        0.075188    0.287195  ...                 -0.355646                   -0.380263   97800.0
16509            0.586545        0.072801    0.289833  ...                 -0.355646                   -0.380263  222100.0
16510           -1.079841        0.139628    0.308303  ...                 -0.355646                   -0.380263  283500.0
16511            1.856173        1.853254    1.048834  ...                  2.811787                   -0.380263  325000.0

[16512 rows x 9 columns]
2025-09-24 23:39:40,583 - Data_preprocessing.py - DEBUG - Testing DataFrame Build Successfully:       housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0              -0.286324       -0.247012   -0.030301  ...                 -0.355646                   -0.380263   47700.0
1               0.110435       -0.247012    0.121851  ...                 -0.355646                   -0.380263   45800.0
2               1.856173       -0.247012   -0.102419  ...                  2.811787                   -0.380263  500001.0
3              -0.921138       -0.247012    0.244979  ...                 -0.355646                   -0.380263  218600.0
4               0.427842       -0.247012   -0.319653  ...                 -0.355646                    2.629758  278000.0
...                  ...             ...         ...  ...                       ...                         ...       ...
4123           -1.000489       -0.134839   -0.066360  ...                 -0.355646                   -0.380263  263300.0
4124           -0.048268        0.829374    0.196607  ...                 -0.355646                    2.629758  266800.0
4125           -0.286324       -0.001186    0.139441  ...                 -0.355646                   -0.380263  500001.0
4126            0.586545       -0.173026   -0.175417  ...                 -0.355646                   -0.380263   72300.0
4127           -0.921138       -0.180186    0.215077  ...                 -0.355646                   -0.380263  151500.0

[4128 rows x 9 columns]
2025-09-24 23:39:40,863 - Data_preprocessing.py - DEBUG - Preprocessed data saved at Artifacts/Preprocesses
2025-09-24 23:39:40,864 - Data_preprocessing.py - INFO - Preprocessed pipeline complete: %s
2025-09-26 00:57:59,832 - Data_preprocessing.py - ERROR - Error occured while loading the data: [Errno 2] No such file or directory: 'Artifacts/Preprocesses\\test_csv'
2025-09-26 00:57:59,833 - Data_preprocessing.py - ERROR - Evaluation_pipeline failed: [Errno 2] No such file or directory: 'Artifacts/Preprocesses\\test_csv'
2025-09-26 01:00:34,301 - Data_preprocessing.py - INFO - Loaded test data from: Artifacts/Preprocesses
2025-09-26 01:00:35,607 - Data_preprocessing.py - DEBUG - Model loaded from: Artifacts/Models\best_model.pkl
2025-09-26 01:00:35,645 - Data_preprocessing.py - INFO - R2 Score:  0.6887
2025-09-26 01:00:35,646 - Data_preprocessing.py - INFO - mse:  4079856534.2404
2025-09-26 01:00:35,646 - Data_preprocessing.py - INFO - RMSE:  63873.7547
2025-09-26 01:00:35,646 - Data_preprocessing.py - INFO - Evaluation Metrics: {'r2': 0.6886577700560927, 'mse': 4079856534.2403884, 'rmse': np.float64(63873.75465901772)}
2025-09-26 01:20:23,711 - Data_preprocessing.py - INFO - Loaded test data from: Artifacts/Preprocesses
2025-09-26 01:20:23,891 - Data_preprocessing.py - DEBUG - Model loaded from: Artifacts/Models\best_model.pkl
2025-09-26 01:20:23,930 - Data_preprocessing.py - INFO - R2 Score:  0.6887
2025-09-26 01:20:23,931 - Data_preprocessing.py - INFO - mse:  4079856534.2404
2025-09-26 01:20:23,931 - Data_preprocessing.py - INFO - RMSE:  63873.7547
2025-09-26 01:20:23,931 - Data_preprocessing.py - DEBUG - Model evaluation metrics calculated
2025-09-26 01:20:23,933 - Data_preprocessing.py - DEBUG - Metrics saved to: reports/metrics.json
2025-09-26 01:20:23,933 - Data_preprocessing.py - INFO - Evaluation Metrics: {'r2': 0.6886577700560927, 'mse': 4079856534.2403884, 'mae': 44453.267982390156, 'rmse': np.float64(63873.75465901772)}
2025-09-26 01:43:12,264 - Data_preprocessing.py - DEBUG - Ingested data loaded from: {path}
2025-09-26 01:43:12,269 - Data_preprocessing.py - DEBUG - Total missing values in the DataFrame: 
longitude               0
latitude                0
housing_median_age      0
total_rooms             0
total_bedrooms        207
population              0
households              0
median_income           0
median_house_value      0
ocean_proximity         0
dtype: int64
2025-09-26 01:43:12,281 - Data_preprocessing.py - DEBUG - Values counts for ocean_proximity:
ocean_proximity
<1H OCEAN     9136
INLAND        6551
NEAR OCEAN    2658
NEAR BAY      2290
ISLAND           5
Name: count, dtype: int64
2025-09-26 01:43:12,298 - Data_preprocessing.py - DEBUG - Missing values in total_bedrooms filled with total median: 435.0
2025-09-26 01:43:12,330 - Data_preprocessing.py - DEBUG - Duplicates rows dropped successfully
2025-09-26 01:43:12,340 - Data_preprocessing.py - DEBUG - Applied one-hot encoding on ocean_proximity
2025-09-26 01:43:12,370 - Data_preprocessing.py - DEBUG - X in Dataframe:        housing_median_age  total_bedrooms  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN
0                    41.0           129.0  ...                      True                       False
1                    21.0          1106.0  ...                      True                       False
2                    52.0           190.0  ...                      True                       False
3                    52.0           235.0  ...                      True                       False
4                    52.0           280.0  ...                      True                       False
...                   ...             ...  ...                       ...                         ...
20635                25.0           374.0  ...                     False                       False
20636                18.0           150.0  ...                     False                       False
20637                17.0           485.0  ...                     False                       False
20638                18.0           409.0  ...                     False                       False
20639                16.0           616.0  ...                     False                       False

[20640 rows x 8 columns]
2025-09-26 01:43:12,375 - Data_preprocessing.py - DEBUG - y in Dataframe: 0        452600.0
1        358500.0
2        352100.0
3        341300.0
4        342200.0
           ...   
20635     78100.0
20636     77100.0
20637     92300.0
20638     84700.0
20639     89400.0
Name: median_house_value, Length: 20640, dtype: float64
2025-09-26 01:43:12,386 - Data_preprocessing.py - DEBUG - Performed train_test split
2025-09-26 01:43:12,406 - Data_preprocessing.py - DEBUG - Preprocessing complete
2025-09-26 01:43:12,433 - Data_preprocessing.py - DEBUG - Training DataFrame Build Successfully:        housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0                0.348490        0.211228    0.768276  ...                 -0.355646                    2.629758  103000.0
1                1.618118        0.593094   -0.098901  ...                 -0.355646                    2.629758  382100.0
2               -1.952710       -0.495226   -0.449818  ...                 -0.355646                    2.629758  172600.0
3                0.586545       -0.409306   -0.007434  ...                 -0.355646                    2.629758   93400.0
4                1.142008       -0.256559   -0.485877  ...                 -0.355646                   -0.380263   96500.0
...                   ...             ...         ...  ...                       ...                         ...       ...
16507            0.507194       -0.805492   -0.675847  ...                 -0.355646                   -0.380263  229200.0
16508            0.348490        0.075188    0.287195  ...                 -0.355646                   -0.380263   97800.0
16509            0.586545        0.072801    0.289833  ...                 -0.355646                   -0.380263  222100.0
16510           -1.079841        0.139628    0.308303  ...                 -0.355646                   -0.380263  283500.0
16511            1.856173        1.853254    1.048834  ...                  2.811787                   -0.380263  325000.0

[16512 rows x 9 columns]
2025-09-26 01:43:12,461 - Data_preprocessing.py - DEBUG - Testing DataFrame Build Successfully:       housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0              -0.286324       -0.247012   -0.030301  ...                 -0.355646                   -0.380263   47700.0
1               0.110435       -0.247012    0.121851  ...                 -0.355646                   -0.380263   45800.0
2               1.856173       -0.247012   -0.102419  ...                  2.811787                   -0.380263  500001.0
3              -0.921138       -0.247012    0.244979  ...                 -0.355646                   -0.380263  218600.0
4               0.427842       -0.247012   -0.319653  ...                 -0.355646                    2.629758  278000.0
...                  ...             ...         ...  ...                       ...                         ...       ...
4123           -1.000489       -0.134839   -0.066360  ...                 -0.355646                   -0.380263  263300.0
4124           -0.048268        0.829374    0.196607  ...                 -0.355646                    2.629758  266800.0
4125           -0.286324       -0.001186    0.139441  ...                 -0.355646                   -0.380263  500001.0
4126            0.586545       -0.173026   -0.175417  ...                 -0.355646                   -0.380263   72300.0
4127           -0.921138       -0.180186    0.215077  ...                 -0.355646                   -0.380263  151500.0

[4128 rows x 9 columns]
2025-09-26 01:43:13,221 - Data_preprocessing.py - DEBUG - Preprocessed data saved at Artifacts/Preprocesses
2025-09-26 01:43:13,226 - Data_preprocessing.py - INFO - Preprocessed pipeline complete: %s
2025-09-26 01:45:00,349 - Data_preprocessing.py - DEBUG - Ingested data loaded from: {path}
2025-09-26 01:45:00,354 - Data_preprocessing.py - DEBUG - Total missing values in the DataFrame: 
longitude               0
latitude                0
housing_median_age      0
total_rooms             0
total_bedrooms        207
population              0
households              0
median_income           0
median_house_value      0
ocean_proximity         0
dtype: int64
2025-09-26 01:45:00,360 - Data_preprocessing.py - DEBUG - Values counts for ocean_proximity:
ocean_proximity
<1H OCEAN     9136
INLAND        6551
NEAR OCEAN    2658
NEAR BAY      2290
ISLAND           5
Name: count, dtype: int64
2025-09-26 01:45:00,367 - Data_preprocessing.py - DEBUG - Missing values in total_bedrooms filled with total median: 435.0
2025-09-26 01:45:00,386 - Data_preprocessing.py - DEBUG - Duplicates rows dropped successfully
2025-09-26 01:45:00,396 - Data_preprocessing.py - DEBUG - Applied one-hot encoding on ocean_proximity
2025-09-26 01:45:00,422 - Data_preprocessing.py - DEBUG - X in Dataframe:        housing_median_age  total_bedrooms  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN
0                    41.0           129.0  ...                      True                       False
1                    21.0          1106.0  ...                      True                       False
2                    52.0           190.0  ...                      True                       False
3                    52.0           235.0  ...                      True                       False
4                    52.0           280.0  ...                      True                       False
...                   ...             ...  ...                       ...                         ...
20635                25.0           374.0  ...                     False                       False
20636                18.0           150.0  ...                     False                       False
20637                17.0           485.0  ...                     False                       False
20638                18.0           409.0  ...                     False                       False
20639                16.0           616.0  ...                     False                       False

[20640 rows x 8 columns]
2025-09-26 01:45:00,429 - Data_preprocessing.py - DEBUG - y in Dataframe: 0        452600.0
1        358500.0
2        352100.0
3        341300.0
4        342200.0
           ...   
20635     78100.0
20636     77100.0
20637     92300.0
20638     84700.0
20639     89400.0
Name: median_house_value, Length: 20640, dtype: float64
2025-09-26 01:45:00,435 - Data_preprocessing.py - DEBUG - Performed train_test split
2025-09-26 01:45:00,462 - Data_preprocessing.py - DEBUG - Preprocessing complete
2025-09-26 01:45:00,492 - Data_preprocessing.py - DEBUG - Training DataFrame Build Successfully:        housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0                0.348490        0.211228    0.768276  ...                 -0.355646                    2.629758  103000.0
1                1.618118        0.593094   -0.098901  ...                 -0.355646                    2.629758  382100.0
2               -1.952710       -0.495226   -0.449818  ...                 -0.355646                    2.629758  172600.0
3                0.586545       -0.409306   -0.007434  ...                 -0.355646                    2.629758   93400.0
4                1.142008       -0.256559   -0.485877  ...                 -0.355646                   -0.380263   96500.0
...                   ...             ...         ...  ...                       ...                         ...       ...
16507            0.507194       -0.805492   -0.675847  ...                 -0.355646                   -0.380263  229200.0
16508            0.348490        0.075188    0.287195  ...                 -0.355646                   -0.380263   97800.0
16509            0.586545        0.072801    0.289833  ...                 -0.355646                   -0.380263  222100.0
16510           -1.079841        0.139628    0.308303  ...                 -0.355646                   -0.380263  283500.0
16511            1.856173        1.853254    1.048834  ...                  2.811787                   -0.380263  325000.0

[16512 rows x 9 columns]
2025-09-26 01:45:00,512 - Data_preprocessing.py - DEBUG - Testing DataFrame Build Successfully:       housing_median_age  total_bedrooms  population  ...  ocean_proximity_NEAR BAY  ocean_proximity_NEAR OCEAN    target
0              -0.286324       -0.247012   -0.030301  ...                 -0.355646                   -0.380263   47700.0
1               0.110435       -0.247012    0.121851  ...                 -0.355646                   -0.380263   45800.0
2               1.856173       -0.247012   -0.102419  ...                  2.811787                   -0.380263  500001.0
3              -0.921138       -0.247012    0.244979  ...                 -0.355646                   -0.380263  218600.0
4               0.427842       -0.247012   -0.319653  ...                 -0.355646                    2.629758  278000.0
...                  ...             ...         ...  ...                       ...                         ...       ...
4123           -1.000489       -0.134839   -0.066360  ...                 -0.355646                   -0.380263  263300.0
4124           -0.048268        0.829374    0.196607  ...                 -0.355646                    2.629758  266800.0
4125           -0.286324       -0.001186    0.139441  ...                 -0.355646                   -0.380263  500001.0
4126            0.586545       -0.173026   -0.175417  ...                 -0.355646                   -0.380263   72300.0
4127           -0.921138       -0.180186    0.215077  ...                 -0.355646                   -0.380263  151500.0

[4128 rows x 9 columns]
2025-09-26 01:45:01,226 - Data_preprocessing.py - DEBUG - Preprocessed data saved at Artifacts/Preprocesses
2025-09-26 01:45:01,227 - Data_preprocessing.py - INFO - Preprocessed pipeline complete: %s
