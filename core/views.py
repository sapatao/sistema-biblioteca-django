from django.shortcuts import render
from .models import Livro, Estudante, Emprestimo

def sistema_biblioteca(request):
    # Buscar dados reais do banco
    total_livros = Livro.objects.count()
    total_estudantes = Estudante.objects.count()
    emprestimos_ativos = Emprestimo.objects.filter(devolvido=False).count()
    
    context = {
        'total_livros': total_livros,
        'total_estudantes': total_estudantes,
        'emprestimos_ativos': emprestimos_ativos,
    }
    return render(request, 'core/index.html', context)