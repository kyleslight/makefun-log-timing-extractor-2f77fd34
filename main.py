import os
import re
n,=os.listdir('/input')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+n).read()))),file=open('/output/'+n[:-2]+'out','w'))