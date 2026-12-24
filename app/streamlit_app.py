
import streamlit as st
import pandas as pd
import plotly.express as px
import io

from app.dashboard import get_dashboard_metrics
from app.query_history import (
    save_query,
    get_query_history,
    clear_query_history
)

from sql_generator import generate_sql
from sql_validator import validate_sql
from sql_executor import execute_sql
from result_explainer import explain_results


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI SQL Analyst",
    page_icon="🤖",
    layout="wide"
)


# -----------------------------
# Application Header
# -----------------------------

st.title("🤖 AI SQL Analyst")

st.write(
    "Ask questions about your MySQL database using natural language."
)


# -----------------------------
# Step 1: KPI Dashboard
# -----------------------------

st.header("📊 Business Overview")

try:

    metrics = get_dashboard_metrics()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Products", metrics["total_products"])

    with col2:
        st.metric("Total Customers", metrics["total_customers"])

    with col3:
        st.metric("Total Orders", metrics["total_orders"])

    with col4:
        st.metric(
            "Total Revenue",
            f"₹{float(metrics['total_revenue']):,.2f}"
        )

except Exception as e:

    st.error(f"Unable to load dashboard metrics: {e}")


st.divider()


# -----------------------------
# Step 2: User Question
# -----------------------------

st.header("💬 Ask Your Database")

question = st.text_input(
    "Ask your question:",
    placeholder="Example: Show me the top 5 most expensive products"
)


if st.button("Generate SQL"):

    if not question.strip():

        st.warning("Please enter a question.")
        st.stop()


    # -----------------------------
    # Step 3: Generate SQL
    # -----------------------------

    with st.spinner("Generating SQL..."):

        try:

            sql = generate_sql(question)

        except Exception:

            sql = """
SELECT product_id, product_name, category, price, stock_quantity
FROM products
ORDER BY price DESC
LIMIT 5;
"""

            st.info("Demo Mode: Using a predefined SQL query.")


    # -----------------------------
    # Step 4: Display SQL
    # -----------------------------

    st.subheader("Generated SQL")

    st.code(sql, language="sql")


    # -----------------------------
    # Step 5: Validate SQL
    # -----------------------------

    is_valid, message = validate_sql(sql)

    if not is_valid:

        st.error(f"SQL validation failed: {message}")

        try:

            save_query(question, sql, "Validation Failed")

        except Exception as e:

            st.error(f"Could not save query history: {e}")

        st.stop()


    st.success("SQL validation passed.")


    # -----------------------------
    # Step 6: Execute SQL
    # -----------------------------

    with st.spinner("Executing SQL..."):

        try:

            results = execute_sql(sql)

        except Exception as e:

            st.error(f"Database error: {e}")

            try:

                save_query(question, sql, "Failed")

            except Exception as history_error:

                st.error(
                    f"Could not save query history: {history_error}"
                )

            st.stop()


    # -----------------------------
    # Step 7: Save Successful Query
    # -----------------------------

    try:

        save_query(question, sql, "Success")

        st.success("Query saved in history.")

    except Exception as e:

        st.warning(
            f"Query ran successfully, but history could not be saved: {e}"
        )


    # -----------------------------
    # Step 8: Display Query Results
    # -----------------------------

    st.subheader("📋 Query Results")

    if results:

        df = pd.DataFrame(results)

        st.dataframe(
            df,
            use_container_width=True
        )


        # -----------------------------
        # Step 8.1: Download Results as CSV
        # -----------------------------

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Results as CSV",
            data=csv_data,
            file_name="query_results.csv",
            mime="text/csv"
        )


        # -----------------------------
        # Step 8.2: Download Results as Excel
        # -----------------------------

        excel_buffer = io.BytesIO()

        with pd.ExcelWriter(
            excel_buffer,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                index=False,
                sheet_name="Query Results"
            )

        st.download_button(
            label="📊 Download Results as Excel",
            data=excel_buffer.getvalue(),
            file_name="query_results.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )


        # -----------------------------
        # Step 9: Interactive Charts
        # -----------------------------

        st.subheader("📊 Data Visualization")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if len(df.columns) >= 2 and numeric_columns:

            col1, col2 = st.columns(2)

            with col1:

                x_column = st.selectbox(
                    "Select X-axis:",
                    df.columns.tolist()
                )

            with col2:

                y_column = st.selectbox(
                    "Select Y-axis:",
                    numeric_columns
                )

            chart_type = st.selectbox(
                "Choose Chart Type:",
                ["Bar Chart", "Line Chart", "Scatter Plot"]
            )

            if chart_type == "Bar Chart":

                fig = px.bar(
                    df,
                    x=x_column,
                    y=y_column,
                    title=f"{y_column} by {x_column}"
                )

            elif chart_type == "Line Chart":

                fig = px.line(
                    df,
                    x=x_column,
                    y=y_column,
                    title=f"{y_column} by {x_column}",
                    markers=True
                )

            else:

                fig = px.scatter(
                    df,
                    x=x_column,
                    y=y_column,
                    title=f"{y_column} vs {x_column}"
                )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info(
                "Not enough suitable columns available to generate a chart."
            )

    else:

        st.info("No results found.")


    # -----------------------------
    # Step 10: AI Explanation
    # -----------------------------

    st.subheader("🧠 AI Explanation")

    try:

        explanation = explain_results(
            question,
            sql,
            results
        )

        st.write(explanation)

    except Exception:

        st.info(
            "AI explanation is temporarily unavailable "
            "because the Gemini API may have reached its quota."
        )

        st.write(
            "The query successfully returned the requested database results."
        )


# -----------------------------
# Step 11: Query History
# -----------------------------

st.divider()

st.header("🕘 Query History")

try:

    history = get_query_history()

    if history:

        if st.button("🗑️ Clear Query History"):

            st.session_state["confirm_clear_history"] = True

        if st.session_state.get(
            "confirm_clear_history",
            False
        ):

            st.warning(
                "Are you sure? This will permanently delete all query history."
            )

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Yes, Delete All"):

                    try:

                        clear_query_history()

                        st.session_state["confirm_clear_history"] = False

                        st.success(
                            "Query history cleared successfully!"
                        )

                        st.rerun()

                    except Exception as e:

                        st.error(
                            f"Unable to clear history: {e}"
                        )

            with col2:

                if st.button("Cancel"):

                    st.session_state["confirm_clear_history"] = False

                    st.rerun()


        # Display Query History

        for item in history:

            with st.expander(
                f"Query #{item['id']} | "
                f"{item['created_at']} | "
                f"{item['execution_status']}"
            ):

                st.write("**User Question:**")

                st.write(item["user_question"])

                st.write("**Generated SQL:**")

                st.code(
                    item["generated_sql"],
                    language="sql"
                )

                st.write(
                    f"**Status:** {item['execution_status']}"
                )

    else:

        st.info("No query history available yet.")

except Exception as e:

    st.error(
        f"Unable to load query history: {e}"
    )
