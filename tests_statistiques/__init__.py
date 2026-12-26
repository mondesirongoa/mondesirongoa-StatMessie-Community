"""Tests d'hypothèses : chaque famille reste dans son propre module."""
from .student import student_une_moyenne, student_apparie, student_welch
from .khi_deux import khi_deux_ajustement, khi_deux_independance, khi_deux_variance
from .fisher import fisher_variances
from .kolmogorov_smirnov import kolmogorov_smirnov
from .shapiro_wilk import shapiro_wilk_tableau, shapiro_wilk_p_value

__all__ = [
    'student_une_moyenne', 'student_apparie', 'student_welch',
    'khi_deux_ajustement', 'khi_deux_independance', 'khi_deux_variance',
    'fisher_variances', 'kolmogorov_smirnov',
    'shapiro_wilk_tableau', 'shapiro_wilk_p_value',
]
