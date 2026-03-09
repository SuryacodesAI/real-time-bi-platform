connection: "redshift_connection"

include: "*.view.lkml"

explore: sales {
  label: "Sales Analytics"

  description: "Explore e-commerce sales metrics including revenue, orders, and product performance."

}