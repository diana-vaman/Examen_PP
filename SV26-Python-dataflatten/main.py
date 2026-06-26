def flatten(dictionary, parent_key='',separator=''):
    items=[]
    for key,value in dictionary.items():
        new_key=parent_key+separator+key if parent_key else key
        if isinstance(value,dict):
            items.extend(flatten(value,new_key,separator=separator).items())
        else:
            items.append((new_key,value))
    return dict(items)
inregistrare={
    'Nume': 'Bula',
    'Locatia': {
        'Oras': 'Pocreaca',
        'Tara': 'RO',
    },
    'Gen': 'Feminin'
}
inregistrare_flat=flatten(inregistrare)
print(inregistrare_flat)