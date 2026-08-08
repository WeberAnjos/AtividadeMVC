from models.models import Aluno
from models.models import Professor

class AlunoRepository():
    @staticmethod
    def consulta_tudo():
        return Aluno.query.order_by(Aluno.nome).all()
    
    @staticmethod
    def consulta_um(aluno_id):
        return Aluno.query.filter(id = aluno_id).first()

class ProfessorRepository():
    @staticmethod
    def consulta_tudo():
        return Professor.query.order_by(Professor.nome).all()
    
    @staticmethod
    def consulta_um(professor_id):
        return  Professor.query.filter(id = professor_id).first()