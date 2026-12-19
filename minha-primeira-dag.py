from airflow.sdk import dag, task


NOME_DAG = "exercicio-7.1-FRANCISCO-ALBERTO-FONSECA-NETO"

@dag(dag_id=NOME_DAG)
def minha_primeira_dag():

