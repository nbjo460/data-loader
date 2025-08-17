oc login --token=sha256~ZFZCpXMz9Pyo18VJupWDarUgOLayJszvt3Ps33uWkJ4 --server=https://api.rm3.7wse.p1.openshiftapps.com:6443
@REM  oc delete project <project_name>
@REM  oc new-project <data-loader> \ --description="<Test of load data.>" --display-name="<Data-Loader>"
oc new-app mysql --name mysql -e MYSQL_ROOT_PASSWORD=12345 -e MYSQL_DATABASE=load_db -e MYSQL_USER=menachem -e MYSQL_PASSWORD=yarhi
oc create -f C:\Users\Menachem\Desktop\Galil\data-loader\infrastructure\k8s\pvc.yaml
oc set volume deployment/mysql --add --mount-path=/var/lib/mysql --claim-name=mysql-pvc --name mysql-pvc
oc cp .\create_data.sql mysql-68dcc6f4c7-vzn47:/var/lib/mysql
oc cp ./insert_data.sql mysql-68dcc6f4c7-vzn47:/var/lib/mysql
oc exec -it mysql-68dcc6f4c7-bwl78 -- bash
mysql -u menachem -p
use load_db;
source /var/lib/mysql/create_data.sql
source /var/lib/mysql/insert_data.sql
oc expose service/mysql