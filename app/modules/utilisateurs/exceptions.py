class UtilisateurNotFoundException(Exception):
    pass

class EmailAlreadyExistsException(Exception):
    pass

class ProfilConflictException(Exception):
    pass

class InvalidProfileException(Exception):
    pass

class InvalidCredentialsException(Exception):
    pass

class AccessDeniedException(Exception):
    pass