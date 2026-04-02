from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager



class Utilisateur(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Administrateur'),
        ('editeur', 'Éditeur'),
        ('lecteur', 'Lecteur'),
    ]

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mot_de_passe = models.CharField(max_length=255)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"



class ModelePage(models.Model):
    nomModele = models.CharField(max_length=100)
    structure = models.TextField()
    description = models.TextField(blank=True)
    actif = models.BooleanField(default=True)

    def __str__(self):
        return self.nomModele

    class Meta:
        verbose_name = "Modèle de page"
        verbose_name_plural = "Modèles de pages"


class Menu(models.Model):
    titre = models.CharField(max_length=200)
    ordreAffichage = models.PositiveIntegerField(default=0)
    actif = models.BooleanField(default=True)
    visible = models.BooleanField(default=True)
    dateCreation = models.DateTimeField(auto_now_add=True)
    dateModification = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titre

    class Meta:
        verbose_name = "Menu"
        verbose_name_plural = "Menus"
        ordering = ['ordreAffichage']


class Page(models.Model):
    STATUT_CHOICES = [
        ('brouillon', 'Brouillon'),
        ('publiee', 'Publiée'),
        ('archivee', 'Archivée'),
    ]

    titre = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='brouillon')
    dateCreation = models.DateTimeField(auto_now_add=True)
    datePublication = models.DateTimeField(null=True, blank=True)
    dateArchivage = models.DateTimeField(null=True, blank=True)
    auteur = models.ForeignKey( Utilisateur, on_delete=models.SET_NULL, null=True, related_name='pages')
    visible = models.BooleanField(default=True)

    menu = models.ForeignKey(Menu, on_delete=models.SET_NULL, null=True, blank=True, related_name='pages')
    modele = models.ForeignKey(ModelePage, on_delete=models.SET_NULL, null=True, blank=True, related_name='pages')

    def __str__(self):
        return self.titre

    class Meta:
        verbose_name = "Page"
        verbose_name_plural = "Pages"



class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

class Article(models.Model):
    STATUT_CHOICES = [
        ('brouillon', 'Brouillon'),
        ('publie', 'Publié'),
        ('archive', 'Archivé'),
    ]

    titre = models.CharField(max_length=200)
    resume = models.TextField(blank=True)
    contenu = models.TextField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='brouillon')
    dateCreation = models.DateTimeField(auto_now_add=True)
    datePublication = models.DateTimeField(null=True, blank=True)
    dateArchivage = models.DateTimeField(null=True, blank=True)
   
    auteur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, null=True, related_name='articles')
   
    categories = models.ManyToManyField(Categorie, related_name='articles')

    def __str__(self):
        return self.titre

    class Meta:
        verbose_name = "Article"
        verbose_name_plural = "Articles"



class Section(models.Model):
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('inactif', 'Inactif'),
    ]

    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='sections')
    titre = models.CharField(max_length=200)
    ordre = models.PositiveIntegerField(default=0)
    statutAffichage = models.CharField(max_length=20, choices=STATUT_CHOICES, default='actif')
    disposition = models.CharField(max_length=100, blank=True)
    visible = models.BooleanField(default=True)
    auteur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, null=True, related_name='sections')

    def __str__(self):
        return f"{self.page.titre} – {self.titre}"

    class Meta:
        verbose_name = "Section"
        verbose_name_plural = "Sections"
        ordering = ['ordre']


class SousSection(models.Model):
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('inactif', 'Inactif'),
    ]

    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='sous_sections')
    titre = models.CharField(max_length=200)
    ordre = models.PositiveIntegerField(default=0)
    statutAffichage = models.CharField(max_length=20, choices=STATUT_CHOICES, default='actif')
    disposition = models.CharField(max_length=100, blank=True)
    visible = models.BooleanField(default=True)
    auteur = models.ForeignKey(Utilisateur, on_delete=models.SET_NULL, null=True, related_name='sous_sections')

    def __str__(self):
        return f"{self.section.titre} – {self.titre}"

    class Meta:
        verbose_name = "Sous-section"
        verbose_name_plural = "Sous-sections"
        ordering = ['ordre']



class TypeBloc(models.Model):
    description = models.CharField(max_length=200)

    def __str__(self):
        return self.description

    class Meta:
        verbose_name = "Type de bloc"
        verbose_name_plural = "Types de blocs"



class BlocContenu(models.Model):
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='blocs', null=True, blank=True)
    sous_section = models.ForeignKey(SousSection, on_delete=models.CASCADE, related_name='blocs', null=True, blank=True)
    typeBloc = models.ForeignKey(TypeBloc, on_delete=models.SET_NULL, null=True, related_name='blocs')
    position = models.CharField(max_length=100, blank=True)
    largeur = models.PositiveIntegerField(null=True, blank=True)
    hauteur = models.PositiveIntegerField(null=True, blank=True)
    ordre = models.PositiveIntegerField(default=0)
    actif = models.BooleanField(default=True)

    def __str__(self):
        return f"Bloc {self.typeBloc} – ordre {self.ordre}"

    class Meta:
        verbose_name = "Bloc de contenu"
        verbose_name_plural = "Blocs de contenu"
        ordering = ['ordre']


class Contenu(models.Model):
    TYPE_CHOICES = [
        ('texte', 'Texte'),
        ('image', 'Image'),
        ('video', 'Vidéo'),
        ('lien', 'Lien'),
        
    ]

    bloc = models.ForeignKey(BlocContenu, on_delete=models.CASCADE, related_name='contenus')
    typeContenu = models.CharField(max_length=50, choices=TYPE_CHOICES)

    def __str__(self):
        return f"Contenu ({self.typeContenu}) – {self.bloc}"

    class Meta:
        verbose_name = "Contenu"
        verbose_name_plural = "Contenus"


class Media(models.Model):
    TYPE_CHOICES = [
        ('image', 'Image'),
        ('video', 'Vidéo'),
        ('document', 'Document'),
        ('audio', 'Audio'),
    ]

    typeMedia = models.CharField(max_length=50, choices=TYPE_CHOICES)
    cheminStockage = models.CharField(max_length=500)
    dateUpload = models.DateTimeField(auto_now_add=True)
    misEnAvant = models.BooleanField(default=False)

    article = models.ForeignKey(Article, on_delete=models.SET_NULL, null=True, blank=True, related_name='medias')

    def __str__(self):
        return f"{self.typeMedia} – {self.cheminStockage}"

    class Meta:
        verbose_name = "Média"
        verbose_name_plural = "Médias"


class Commentaire(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='commentaires')
    auteur = models.CharField(max_length=100)
    contenu = models.TextField()
    dateCommentaire = models.DateTimeField(auto_now_add=True)
    actif = models.BooleanField(default=True)

    def __str__(self):
        return f"Commentaire de {self.auteur} sur {self.article.titre}"

    class Meta:
        verbose_name = "Commentaire"
        verbose_name_plural = "Commentaires"
        ordering = ['-dateCommentaire']

