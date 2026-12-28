"""Text formatting helpers."""
def format_reviewers( names:list[str] )->str :
        """Return the reviewer names as one comma separated line."""
        if not names :
                return 'No reviewer'
        return ', '.join( names )
