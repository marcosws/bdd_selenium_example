from behave.__main__ import main as behave_main
from datetime import datetime
import sys
import os

def run_tests():
    # Configurar o diretório onde estão os testes
    current_dir = os.path.dirname(os.path.abspath(__file__))
    features_dir = os.path.join(current_dir, 'features')
    
    # Criar diretório para relatórios se não existir
    reports_dir = os.path.join(current_dir, 'reports')
    if not os.path.exists(reports_dir):
        os.makedirs(reports_dir)
    
    # Nome do arquivo de relatório com timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_file = os.path.join(reports_dir, f'test_report_{timestamp}.txt')
    
    # Configurar argumentos para o Behave
    args = [
        features_dir,                    # diretório das features
        '--format=pretty',              # formato de saída padrão
        '--format=plain',               # formato adicional para o arquivo
        f'--outfile={report_file}',     # arquivo de saída
        '-v'                            # verbose output
    ]
    
    print(f"Iniciando execução dos testes...")
    print(f"Os resultados serão salvos em: {report_file}")
    
    # Executar os testes
    try:
        result = behave_main(args)
        success = result == 0
        
        # Ler e mostrar o relatório
        if os.path.exists(report_file):
            print("\nResumo do relatório de testes:")
            print("-" * 50)
            with open(report_file, 'r') as f:
                print(f.read())
        
        # Retornar código de saída
        sys.exit(0 if success else 1)
        
    except Exception as e:
        print(f"Erro ao executar os testes: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    run_tests()
