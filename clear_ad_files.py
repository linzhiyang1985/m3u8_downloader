import os
import sys
import subprocess

if len(sys.argv) > 1:
    os.chdir(sys.argv[1])

ad_md5sum_list = set([
    'ace6e156b43c5cfb00fdc71c9a02a5b2',
    'a93fc7ee2fe342c387a19b45ead25169',
    '069e867e611255d076cf5b01981d5ffc',
    '804aab7335b523c4f9491a920da8df9d',
    'e40a17b7cb0da190140cd0267b8855c0',
    'bd0610c7837b894ecc6c708b96673eed',
    '3ce6bcaaa845f94a8042ec019ba8d127',
    'c09d4b562d1b1ffefab9743a57aa1058',
    'de16834591054f5130c2814a303a4b67',
    'b143c6bad5ba8619b5e4d9b83a83cd0c',
    'ade0f8f79198b52ef2c516031855da09',
    '4a7e75e64384ad27f71073deabd6de02',
    '8f22526c3b6f8545c6a8b80718e5b597',
])

p = subprocess.Popen('md5sum *.ts', shell=True, stdout=subprocess.PIPE)
out = p.stdout.readlines()

for line in out:
    line = line.decode().strip()
    md5, file = line.split()
    if md5 in ad_md5sum_list:
        print('delete file: ', line)
        os.system(f'rm {file}')
