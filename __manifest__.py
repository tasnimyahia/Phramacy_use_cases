{
    'name':'Pharmacy App',
    'category':'App',
    'depends':['sale','product','stock','account','sale_stock'],
    'data':[
        'view/medicine_feature.xml',
        'view/base_view.xml',
        'data/medicine_seqence.xml',
        ],
    'installable': True,
    'application': True,
    
}