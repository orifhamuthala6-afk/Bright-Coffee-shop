# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
Coffee = spark.table("`brightcoffe`.`brightcoff`.`1782394740697_bright_coffee_shop_sales_3`")
coffee = Coffee.toPandas()




# COMMAND ----------

coffee.shape

# COMMAND ----------

# DBTITLE 1,Checking the data
coffee.head(5)

# COMMAND ----------

# DBTITLE 1,CHECKING FOR NULL VALUES
coffee.isnull().sum()

# COMMAND ----------

coffee.duplicated().sum()

# COMMAND ----------

coffee.info()

# COMMAND ----------

# DBTITLE 1,Changing the data type of unit price from string to float
coffee=coffee.astype({"unit_price": float})


# COMMAND ----------

# DBTITLE 1,Calculating the sale price
coffee['Total sale']=coffee['unit_price']*coffee['transaction_qty']
display(coffee['Total sale'])

# COMMAND ----------

coffee['Total sale']=coffee['unit_price']*coffee['transaction_qty']


# COMMAND ----------

# DBTITLE 1,Converting Total sale to float
coffee = coffee.astype({"Total sale": float})


# COMMAND ----------

# DBTITLE 1,checking store performance
coffee.groupby('store_location')['Total sale'].sum()


# COMMAND ----------

# DBTITLE 1,checking product category performance
coffee.groupby('product_category')['Total sale'].sum()

# COMMAND ----------

# DBTITLE 1,checking product type
coffee.groupby('product_type')['Total sale'].sum()

# COMMAND ----------

# DBTITLE 1,Extracting the day name from tran_date
coffee['day_name']=coffee['transaction_date'].dt.day_name()
day_order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
coffee.groupby('day_name')['Total sale'].sum().reindex(day_order)


# COMMAND ----------

# DBTITLE 1,Extracting the month name from tran_ date
coffee['transaction_date'].dt.month_name()

# COMMAND ----------

coffee.describe()

# COMMAND ----------

import pandas as pd
import matplotlib.pyplot as plt
coffee = spark.table("`brightcoffe`.`brightcoff`.`1782394740697_bright_coffee_shop_sales_3`").toPandas()
coffee['Total sale'] = coffee['unit_price'].astype(float) * coffee['transaction_qty']
Total_sale_by_store=coffee.groupby('store_location')['Total sale'].sum()
Total_sale_by_store.plot(kind='pie',
autopct='%.1f%%',
colors=['#6F4E37','#C4A484','#FFDB58']
)
plt.title('Total sale by store location')
plt.xlabel('store_location')
plt.ylabel('')



# COMMAND ----------

coffee['day_name']=coffee['transaction_date'].dt.day_name()
day_order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
Total_sale_by_day_of_week=coffee.groupby('day_name')['Total sale'].sum().reindex(day_order)
Total_sale_by_day_of_week.plot(kind='line',color='#6F4E37'
)
plt.title('Total sale by day of week')
plt.xlabel('day_order')
plt.ylabel('Total sale')                              
 